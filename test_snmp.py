import unittest
from app import get_snmp_data

class TestSNMP(unittest.TestCase):

    def test_snmp_output(self):
        data = get_snmp_data()
        self.assertIsInstance(data, dict)

    def test_keys_exist(self):
        data = get_snmp_data()
        self.assertTrue("Device Name" in data or "Error" in data)

if __name__ == '__main__':
    unittest.main()