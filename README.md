# factory-test-target

Integration fixture for [PR Risk Gate](https://github.com/DustyStudy/pr-risk-gate). `pr-trigger.yml` fires on pull request events and `pr-risk-gate.yml` runs the pinned gate against this small test project; `ci.yml` runs the shared security scans.

It used to also host the [Issue Factory](https://github.com/DustyStudy/issue-factory) caller. That workflow was removed in a8a132e, so any issues or pull requests it opened here are historical.

The helpers are in `greet.py` and their tests in `tests/test_greet.py`.

<!-- gate test: docs-only change -->
