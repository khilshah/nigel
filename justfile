# Run tests
#   just test              - run all tests
#   just test -v           - verbose output
#   just test --cov        - with coverage report
#   just test -x           - stop on first failure
#   just test --lf         - rerun last failed
#   just test -k "pattern" - match test names
test *args:
    uv run pytest {{args}}
