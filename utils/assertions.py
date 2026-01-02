def assert_equal(actual, expected, message="Values are not equal"):
    assert actual == expected, f"{message}. Expected: {expected}, Actual: {actual}"


def assert_not_equal(actual, expected, message="Values are equal but should not be"):
    assert actual != expected, f"{message}. Expected: {expected}, Actual: {actual}"


def assert_true(condition, message="Condition is not true"):
    assert condition, message


def assert_false(condition, message="Condition is not false"):
    assert not condition, message