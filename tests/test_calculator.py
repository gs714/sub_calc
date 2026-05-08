import ipaddress
import unittest

from subnet_calc.calculator import calc_info, parse_input


class TestParseInput(unittest.TestCase):

    def test_dotted_decimal_mask(self):
        net = parse_input("192.168.1.0", "255.255.255.0")
        self.assertEqual(net.prefixlen, 24)
        self.assertEqual(str(net.network_address), "192.168.1.0")

    def test_cidr_with_slash(self):
        net = parse_input("10.0.0.0", "/8")
        self.assertEqual(net.prefixlen, 8)

    def test_cidr_without_slash(self):
        net = parse_input("172.16.0.0", "16")
        self.assertEqual(net.prefixlen, 16)

    def test_host_address_gives_network(self):
        # strict=False: host addr collapses to network addr
        net = parse_input("192.168.1.100", "24")
        self.assertEqual(str(net.network_address), "192.168.1.0")

    def test_empty_ip_raises(self):
        with self.assertRaises(ValueError):
            parse_input("", "24")

    def test_empty_mask_raises(self):
        with self.assertRaises(ValueError):
            parse_input("192.168.1.0", "")

    def test_invalid_ip_raises(self):
        with self.assertRaises(ValueError):
            parse_input("999.999.999.999", "24")

    def test_invalid_mask_raises(self):
        with self.assertRaises(ValueError):
            parse_input("192.168.1.0", "abc")

    def test_invalid_dotted_mask_raises(self):
        with self.assertRaises(ValueError):
            parse_input("192.168.1.0", "255.255.300.0")


class TestCalcInfo(unittest.TestCase):

    def _net(self, cidr):
        return ipaddress.IPv4Network(cidr)

    def test_slash24(self):
        info = calc_info(self._net("192.168.1.0/24"))
        self.assertEqual(info["network_addr"], "192.168.1.0")
        self.assertEqual(info["broadcast"], "192.168.1.255")
        self.assertEqual(info["first_host"], "192.168.1.1")
        self.assertEqual(info["last_host"], "192.168.1.254")
        self.assertEqual(info["prefix_len"], 24)
        self.assertEqual(info["netmask"], "255.255.255.0")
        self.assertEqual(info["num_hosts"], 254)

    def test_slash30(self):
        info = calc_info(self._net("10.0.0.0/30"))
        self.assertEqual(info["first_host"], "10.0.0.1")
        self.assertEqual(info["last_host"], "10.0.0.2")
        self.assertEqual(info["num_hosts"], 2)

    def test_slash31(self):
        # RFC 3021 point-to-point: both addresses are usable
        info = calc_info(self._net("10.0.0.0/31"))
        self.assertEqual(info["first_host"], "10.0.0.0")
        self.assertEqual(info["last_host"], "10.0.0.1")
        self.assertEqual(info["num_hosts"], 2)

    def test_slash32(self):
        info = calc_info(self._net("10.0.0.1/32"))
        self.assertEqual(info["first_host"], "10.0.0.1")
        self.assertEqual(info["last_host"], "10.0.0.1")
        self.assertEqual(info["num_hosts"], 1)

    def test_slash8(self):
        info = calc_info(self._net("10.0.0.0/8"))
        self.assertEqual(info["broadcast"], "10.255.255.255")
        self.assertEqual(info["num_hosts"], 16777214)


if __name__ == "__main__":
    unittest.main()
