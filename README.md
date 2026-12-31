# Algorithm-p

Algorithm-p is a dependency-free Python framework for rule-based trading applications.
It provides an EMA crossover strategy, simulated broker, desktop Tkinter app,
mobile-compatible HTTP JSON API, optional serial hardware adapter, and CLI.

> This software does not execute real trades. Add a licensed broker integration only after testing and regulatory review.

## Run

```bash
python -m algorithm_p.cli
python -m algorithm_p.desktop
python -m algorithm_p.api
```

CLI example:

```bash
python -m algorithm_p.cli 100 101 103 102 104
```

The API listens on `http://127.0.0.1:8080`. POST a price history to `/decision`:

```json
{"prices":[100,101,103,102,104],"capital":10000,"risk_percent":1}
```

Hardware devices can implement `algorithm_p.hardware.DeviceAdapter` or use
`SerialDeviceAdapter` with a platform serial port and JSON-lines protocol.
