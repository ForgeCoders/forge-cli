# Tests

Run the CLI tests from the repository root with Python 3.10 or later:

```bash
python3 -m unittest discover -s tests -v
```

The tests run the actual entry point and check the banner, help output and
error handling. They use only the standard library.
