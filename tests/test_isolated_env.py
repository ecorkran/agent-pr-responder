import os
import subprocess
from pathlib import Path

from review_agent.process import GH_ENV_OVERRIDES
from review_agent.workspace import build_isolated_env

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
    env = build_isolated_env(PARENT, tmp_path)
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
    env = build_isolated_env({"PATH": "/bin"}, tmp_path)
    assert "LC_ALL" not in env
    assert "HOME" not in env


def test_real_child_sees_one_empty_credential_helper(tmp_path: Path) -> None:
    env = build_isolated_env(os.environ, tmp_path)
    completed = subprocess.run(
        ["git", "config", "--get-all", "credential.helper"],
        env=env,
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=True,
    )
    assert completed.stdout == "\n"
