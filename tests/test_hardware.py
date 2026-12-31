from algorithm_p.engine import HardwareCommand
from algorithm_p.hardware import InMemoryDeviceAdapter


def test_in_memory_hardware_adapter():
    adapter = InMemoryDeviceAdapter()
    command = HardwareCommand("signal", {"led": "green"})

    adapter.send(command)

    assert adapter.commands == [command]
