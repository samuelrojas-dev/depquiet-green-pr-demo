from app import Walker, host_label, lexer_name


def test_the_list_starts_at_the_top() -> None:
    assert Walker().focus == 0


def test_host_label() -> None:
    assert host_label("bücher.example") == "xn--bcher-kva.example"


def test_lexer_name() -> None:
    assert lexer_name("python") == "Python"
