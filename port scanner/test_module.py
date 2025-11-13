import unittest
import port_scanner


class UnitTests(unittest.TestCase):
    
    def test_port_scanner_exists(self):
        """Test that get_open_ports function exists"""
        self.assertTrue(hasattr(port_scanner, 'get_open_ports'))
    
    def test_invalid_hostname(self):
        """Test invalid hostname returns error"""
        result = port_scanner.get_open_ports("invalid.hostname.fakesite", [20, 80])
        self.assertEqual(result, "Error: Invalid hostname")
    
    def test_invalid_ip_address(self):
        """Test invalid IP address returns error"""
        result = port_scanner.get_open_ports("266.255.255.255", [20, 80])
        self.assertEqual(result, "Error: Invalid IP address")
    
    def test_invalid_ip_address_2(self):
        """Test another invalid IP address"""
        result = port_scanner.get_open_ports("192.168.1.300", [20, 80])
        self.assertEqual(result, "Error: Invalid IP address")
    
    def test_return_list_without_verbose(self):
        """Test that function returns a list when verbose=False"""
        result = port_scanner.get_open_ports("127.0.0.1", [20, 80])
        self.assertIsInstance(result, list)
    
    def test_return_string_with_verbose(self):
        """Test that function returns a string when verbose=True"""
        result = port_scanner.get_open_ports("127.0.0.1", [20, 80], True)
        self.assertIsInstance(result, str)
    
    def test_verbose_format(self):
        """Test that verbose output has correct format"""
        result = port_scanner.get_open_ports("127.0.0.1", [20, 80], True)
        self.assertIn("Open ports for", result)
        self.assertIn("PORT", result)
        self.assertIn("SERVICE", result)
    
    def test_port_range(self):
        """Test that function scans within the given port range"""
        result = port_scanner.get_open_ports("127.0.0.1", [20, 25])
        # All ports in result should be within range
        for port in result:
            self.assertGreaterEqual(port, 20)
            self.assertLessEqual(port, 25)
    
    def test_ip_address_input(self):
        """Test that function accepts IP address as input"""
        result = port_scanner.get_open_ports("127.0.0.1", [20, 80])
        self.assertIsInstance(result, list)
    
    def test_hostname_input(self):
        """Test that function accepts hostname as input"""
        result = port_scanner.get_open_ports("localhost", [20, 80])
        self.assertIsInstance(result, list)


class VerboseTests(unittest.TestCase):
    
    def test_verbose_includes_hostname(self):
        """Test verbose output includes hostname"""
        result = port_scanner.get_open_ports("localhost", [20, 80], True)
        self.assertIn("localhost", result)
    
    def test_verbose_includes_ip(self):
        """Test verbose output includes IP address"""
        result = port_scanner.get_open_ports("localhost", [20, 80], True)
        self.assertIn("127.0.0.1", result)
    
    def test_verbose_format_spacing(self):
        """Test verbose output has proper spacing"""
        result = port_scanner.get_open_ports("127.0.0.1", [20, 80], True)
        lines = result.split('\n')
        # Should have at least 2 lines (header + column titles)
        self.assertGreaterEqual(len(lines), 2)
        # Check column headers
        if len(lines) > 1:
            self.assertIn("PORT", lines[1])
            self.assertIn("SERVICE", lines[1])


class ErrorHandlingTests(unittest.TestCase):
    
    def test_malformed_hostname(self):
        """Test various malformed hostnames"""
        invalid_hosts = [
            "this is not a valid hostname",
            "invalid..hostname",
            "definitely.not.a.real.site.xyz123abc"
        ]
        for host in invalid_hosts:
            result = port_scanner.get_open_ports(host, [20, 80])
            self.assertEqual(result, "Error: Invalid hostname")
    
    def test_ip_out_of_range(self):
        """Test IP addresses with values out of range"""
        invalid_ips = [
            "999.999.999.999",
            "256.1.1.1",
            "1.256.1.1",
            "1.1.256.1",
            "1.1.1.256"
        ]
        for ip in invalid_ips:
            result = port_scanner.get_open_ports(ip, [20, 80])
            self.assertEqual(result, "Error: Invalid IP address")


if __name__ == "__main__":
    unittest.main()