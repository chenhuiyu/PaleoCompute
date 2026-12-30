import unittest
import numpy as np
from paleocompute.sdm import SparseDistributedMemory

class TestSDM(unittest.TestCase):
    def test_single_write(self):
        m = SparseDistributedMemory(8, 32, 8)
        key = np.zeros(8, dtype=np.uint8)
        value = np.arange(8) % 2
        self.assertEqual(m.write(key, value), 32)
        np.testing.assert_array_equal(m.read(key), value)

    def test_no_location(self):
        m = SparseDistributedMemory(8, 1, 0)
        self.assertIsNone(m.read(1 - m.addresses[0]))

    def test_invalid_vector(self):
        m = SparseDistributedMemory(8, 1, 0)
        with self.assertRaises(ValueError):
            m.write(np.zeros(8), np.full(8, 2))
