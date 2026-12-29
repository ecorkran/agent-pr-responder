from agent_pr_responder.logins import login_in


def test_ignores_case() -> None:
    assert login_in("Copilot-Pull-Request-Reviewer", ["copilot-pull-request-reviewer"])


def test_none_is_false() -> None:
    assert not login_in(None, ["a"])


def test_login_not_in_list() -> None:
    assert not login_in("b", ["a", "c"])
