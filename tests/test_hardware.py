import json
import unittest

from algorithm_p.engine import HardwareCommand
from algorithm_p.hardware import InMemoryDeviceAdapter


class HardwareAdapterTests(unittest.TestCase):
    def test_in_memory_adapter_records_json_serializable_commands(self):
        adapter = InMemoryDeviceAdapter()
        command = HardwareCommand("signal", {"led": "green"})

        adapter.send(command)

        self.assertEqual(adapter.commands, [command])
        self.assertEqual(
            json.loads(command.as_json()),
            {"action": "signal", "payload": {"led": "green"}},
        )


if __name__ == "__main__":
    unittest.main()
