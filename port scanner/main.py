import port_scanner

# Test the port scanner
print("Testing port scanner...\n")

# Test 1: Scan IP address without verbose mode
print("Test 1: Scanning 209.216.230.240 ports 440-445")
result = port_scanner.get_open_ports("209.216.230.240", [440, 445])
print(f"Result: {result}\n")

# Test 2: Scan hostname without verbose mode
print("Test 2: Scanning www.stackoverflow.com ports 79-82")
result = port_scanner.get_open_ports("www.stackoverflow.com", [79, 82])
print(f"Result: {result}\n")

# Test 3: Scan with verbose mode
print("Test 3: Scanning scanme.nmap.org ports 20-80 (verbose)")
result = port_scanner.get_open_ports("scanme.nmap.org", [20, 80], True)
print(result)
print()

# Test 4: Invalid hostname
print("Test 4: Invalid hostname")
result = port_scanner.get_open_ports("invalid.hostname.fakesite", [20, 80])
print(f"Result: {result}\n")

# Test 5: Invalid IP address
print("Test 5: Invalid IP address")
result = port_scanner.get_open_ports("266.255.255.255", [20, 80])
print(f"Result: {result}\n")

# Test 6: Scan localhost
print("Test 6: Scanning localhost ports 20-100")
result = port_scanner.get_open_ports("127.0.0.1", [20, 100])
print(f"Result: {result}\n")

# Import and run unit tests
print("\n" + "="*50)
print("Running unit tests...")
print("="*50 + "\n")

try:
    from test_module import *
    import unittest
    unittest.main(argv=[''], exit=False, verbosity=2)
except ImportError:
    print("test_module.py not found. Please create unit tests.")
except Exception as e:
    print(f"Error running tests: {e}")