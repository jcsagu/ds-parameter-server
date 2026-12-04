import unittest

from tests.helpers import NodeTestCase
from worker_emulator import worker_loop


class TestParameterServerB(NodeTestCase):
    def test_b1(self):
        worker_loop(
            server_addr = self.server_node.address,
            worker_id = 111,
            T = 5,
            width = 1,
            key_range = range(0, 100),
            seed = 10,
            keys_per_iter = 3
        )

if __name__ == "__main__":
    unittest.main()
