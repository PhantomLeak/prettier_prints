# Contributing to prettier_prints

Thanks for your interest! Bug reports, ideas, docs fixes and code are all welcome, and you don't
need to be an expert to help. Issues labeled
[`good first issue`](https://github.com/PhantomLeak/prettier_prints/labels/good%20first%20issue)
are a good place to start.

By taking part you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Reporting bugs and requesting features
Open an [issue](https://github.com/PhantomLeak/prettier_prints/issues/new/choose) and pick a template.
For bugs, include your Python version, OS/terminal, and a small snippet that reproduces the problem.
Security problems should be reported privately: see [SECURITY.md](SECURITY.md).

## Development setup
```bash
git clone https://github.com/PhantomLeak/prettier_prints.git
cd prettier_prints
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install pytest
```

## Running tests
```bash
python -m pytest            # results only
python -m pytest --output   # also show color swatches and JSON samples in your terminal
```

## Making a change
1. Fork the repo and create a branch from `main`.
2. Keep the change focused: one fix or feature per pull request.
3. Add or update tests in `tests/` for any behavior change.
4. Update `README.md` if you change or add public API.
5. Make sure `python -m pytest` passes, then open a pull request and fill in the template.

## Project principles
- **Zero runtime dependencies.** Standard library only, please.
- **Small and readable** beats clever.
- **Don't break existing imports.** `prettier_prints.prettier_printsv2` and `prettier_prints.prettier_prints`
  (v1) are still used by people; new APIs are added alongside them.
