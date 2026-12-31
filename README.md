# Algorithm-p

Algorithm-p is a dependency-free Python framework for rule-based trading applications.
It provides an EMA crossover strategy, simulated broker, desktop Tkinter app,
mobile-compatible HTTP JSON API, optional serial hardware adapter, and CLI.

> This software does not execute real trades. Add a licensed broker integration only after testing and regulatory review.

## Run

```bash
python -m algorithm_p.cli 100 101 103 102 104
python -m algorithm_p.desktop
python -m algorithm_p.api
```

To use the command-line interface:

```bash
python -m algorithm_p.cli 100 101 103 102 104
```

The API listens on `http://127.0.0.1:8080`. POST a price history to `/decision`:

```json
{"prices":[100,101,103,102,104],"capital":10000,"risk_percent":1}
```

Hardware devices can implement `algorithm_p.hardware.DeviceAdapter` or use
`SerialDeviceAdapter` with a platform serial port and JSON-lines protocol.

## Test and publish

Run the dependency-free test suite locally with:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs tests on Python 3.10–3.14 for pushes and pull requests. To
publish a package, update the version in `pyproject.toml`, create a matching
GitHub release tag such as `v0.2.0`, and publish the release. The release job
builds a wheel and publishes it to PyPI using GitHub's trusted publishing
(OIDC); configure a PyPI trusted publisher for `Comprehensive-Hacktechz/Algorithm-p`
and `.github/workflows/python.yml` in the `pypi` environment before the first
release. For a new PyPI project, configure it as a pending publisher.
