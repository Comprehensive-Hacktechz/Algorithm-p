"""Hardware adapter abstractions for IoT and embedded devices."""

from abc import ABC, abstractmethod

from .engine import HardwareCommand


class DeviceAdapter(ABC):
    @abstractmethod
    def send(self, command: HardwareCommand) -> None:
        """Send a command to a hardware device."""

    @abstractmethod
    def close(self) -> None:
        """Release device resources."""


class InMemoryDeviceAdapter(DeviceAdapter):
    """Safe adapter used for tests and desktop/mobile previews."""

    def __init__(self) -> None:
        self.commands: list[HardwareCommand] = []

    def send(self, command: HardwareCommand) -> None:
        self.commands.append(command)

    def close(self) -> None:
        pass


class SerialDeviceAdapter(DeviceAdapter):
    """JSON-lines serial adapter. Requires optional pyserial package."""

    def __init__(self, port: str, baudrate: int = 115200) -> None:
        try:
            import serial
        except ImportError as exc:
            raise RuntimeError("Install pyserial to use SerialDeviceAdapter") from exc

        self.connection = serial.Serial(port, baudrate=baudrate, timeout=1)

    def send(self, command: HardwareCommand) -> None:
        self.connection.write((command.as_json() + "\n").encode("utf-8"))

    def close(self) -> None:
        self.connection.close()
