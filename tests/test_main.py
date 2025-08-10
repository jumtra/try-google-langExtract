from my_module.main import add, subtract


def test_add() -> None:  # noqa: D103
    assert add(1, 2) == 3  # noqa: PLR2004
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_subtract() -> None:  # noqa: D103
    assert subtract(5, 3) == 2  # noqa: PLR2004
    assert subtract(3, 5) == -2  # noqa: PLR2004
    assert subtract(0, 0) == 0
    assert subtract(0, 0) == 0
