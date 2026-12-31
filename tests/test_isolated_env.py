import os
import subprocess
from pathlib import Path

from agent_pr_responder.process import GH_ENV_OVERRIDES, OsUser
from agent_pr_responder.workspace import build_isolated_env
from agent_pr_responder.workspace.workspace_paths import JobPaths

GIT_ENTRIES = {
    "GIT_CONFIG_NOSYSTEM",
    "GIT_CONFIG_GLOBAL",
    "GIT_CONFIG_COUNT",
    "GIT_CONFIG_KEY_0",
    "GIT_CONFIG_VALUE_0",
    "GIT_TERMINAL_PROMPT",
}
NETWORK_NAMES = {
    "HTTP_PROXY": "http://proxy:1",
    "HTTPS_PROXY": "http://proxy:2",
    "NO_PROXY": "localhost",
    "http_proxy": "http://proxy:3",
    "https_proxy": "http://proxy:4",
    "no_proxy": "127.0.0.1",
    "SSL_CERT_FILE": "/certs/file.pem",
    "SSL_CERT_DIR": "/certs",
}
PARENT = {
    "PATH": "/usr/bin:/bin",
    "HOME": "/home/person",
    "USER": "person",
    "LANG": "en_US.UTF-8",
    "TMPDIR": "/tmp/person",
    "GH_TOKEN": "gh-token",
    "GITHUB_TOKEN": "github-token",
    "GH_ENTERPRISE_TOKEN": "enterprise-token",
    "SSH_AUTH_SOCK": "/tmp/agent.sock",
    "GH_CONFIG_DIR": "/home/person/.config/gh",
    "UNRELATED": "value",
    **NETWORK_NAMES,
}


def test_exact_keys(tmp_path: Path) -> None:
    env = build_isolated_env(PARENT, tmp_path, tmp_path / "gitconfig", None)
    expected = (
        {"PATH", "HOME", "USER", "LANG", "TMPDIR", "GH_CONFIG_DIR"}
        | set(NETWORK_NAMES)
        | set(GH_ENV_OVERRIDES)
        | GIT_ENTRIES
    )
    assert set(env) == expected
    assert env["GH_CONFIG_DIR"] == str(tmp_path)
    assert env["GIT_CONFIG_GLOBAL"] == os.devnull
    assert env["GIT_CONFIG_VALUE_0"] == ""
    for name, value in NETWORK_NAMES.items():
        assert env[name] == value


def test_name_unset_in_parent_is_absent(tmp_path: Path) -> None:
    env = build_isolated_env({"PATH": "/bin"}, tmp_path, tmp_path / "gitconfig", None)
    assert "LC_ALL" not in env
    assert "HOME" not in env


def test_real_child_sees_one_empty_credential_helper(tmp_path: Path) -> None:
    env = build_isolated_env(os.environ, tmp_path, tmp_path / "gitconfig", None)
    completed = subprocess.run(
        ["git", "config", "--get-all", "credential.helper"],
        env=env,
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=True,
    )
    assert completed.stdout == "\n"


WORKER = OsUser("worker", 10001, 10001, Path("/home/worker"))


def test_without_a_worker_user_the_git_file_is_not_used(tmp_path: Path) -> None:
    env = build_isolated_env(PARENT, tmp_path, tmp_path / "gitconfig", None)
    assert env["GIT_CONFIG_GLOBAL"] == os.devnull
    assert env["GIT_CONFIG_COUNT"] == "1"


def test_worker_user_environment(tmp_path: Path) -> None:
    git_file = tmp_path / "gitconfig"
    env = build_isolated_env(PARENT, tmp_path, git_file, WORKER)
    assert env["HOME"] == "/home/worker"
    assert env["USER"] == "worker"
    assert env["GIT_CONFIG_GLOBAL"] == str(git_file)
    assert env["GIT_CONFIG_COUNT"] == "3"
    pairs = {
        (env[f"GIT_CONFIG_KEY_{index}"], env[f"GIT_CONFIG_VALUE_{index}"])
        for index in range(3)
    }
    assert pairs == {
        ("credential.helper", ""),
        ("core.excludesFile", os.devnull),
        ("core.attributesFile", os.devnull),
    }
    assert set(env) == (
        {"PATH", "HOME", "USER", "LANG", "TMPDIR", "GH_CONFIG_DIR"}
        | set(NETWORK_NAMES)
        | set(GH_ENV_OVERRIDES)
        | GIT_ENTRIES
        | {"GIT_CONFIG_KEY_1", "GIT_CONFIG_VALUE_1"}
        | {"GIT_CONFIG_KEY_2", "GIT_CONFIG_VALUE_2"}
    )
    assert "/home/person" not in env.values()
    for name in ("GH_TOKEN", "GITHUB_TOKEN", "GH_ENTERPRISE_TOKEN"):
        assert name not in env


def test_real_git_reads_the_null_device_as_the_excludes_file(tmp_path: Path) -> None:
    git_file = tmp_path / "gitconfig"
    git_file.write_text("[core]\n\texcludesFile = /somewhere/else\n", "utf-8")
    env = build_isolated_env(os.environ, tmp_path, git_file, WORKER)
    completed = subprocess.run(
        ["git", "config", "--get", "core.excludesFile"],
        env=env,
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=True,
    )
    assert completed.stdout.strip() == os.devnull


def test_the_model_token_reaches_the_worker_when_set(tmp_path: Path) -> None:
    parent = {**PARENT, "CLAUDE_CODE_OAUTH_TOKEN": "model-token"}
    env = build_isolated_env(parent, tmp_path, tmp_path / "gitconfig", WORKER)
    assert env["CLAUDE_CODE_OAUTH_TOKEN"] == "model-token"


def test_a_shared_job_has_its_own_home_and_no_model_token(tmp_path: Path) -> None:
    parent = {**PARENT, "CLAUDE_CODE_OAUTH_TOKEN": "model-token"}
    job = JobPaths(tmp_path / "job")
    files = (job.gh_config_dir, job.git_config)
    plain = build_isolated_env(parent, *files, WORKER)

    env = build_isolated_env(parent, *files, WORKER, job)

    del plain["CLAUDE_CODE_OAUTH_TOKEN"]
    assert env == {
        **plain,
        "HOME": str(tmp_path / "job" / "home"),
        "TMPDIR": str(tmp_path / "job" / "home" / "tmp"),
    }
