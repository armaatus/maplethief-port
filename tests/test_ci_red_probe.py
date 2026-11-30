"""Fails on purpose: the post-merge probe for #329 (a red pull request is blocked) and #339
(the weekly report opens and updates its issue). Never merged."""


def test_fails_on_purpose():
    assert False, "red on purpose (#329, #339)"
