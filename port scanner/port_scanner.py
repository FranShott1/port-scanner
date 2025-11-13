import socket
import re
from common_ports import ports_and_services


def get_open_ports(target, port_range, verbose=False):
    """
    Scan for open ports on a target host.
    
    Args:
        target: URL or IP address to scan
        port_range: List of two numbers [start_port, end_port]
        verbose: Boolean for verbose output (default False)
    
    Returns:
        List of open ports or formatted string if verbose=True
    """
    open_ports = []
    
    # Determine if target is IP or hostname
    ip_pattern = re.compile(r'^(\d{1,3}\.){3}\d{1,3}$')
    is_ip = bool(ip_pattern.match(target))
    
    # Get IP address and validate
    try:
        if is_ip:
            # Validate IP address
            parts = target.split('.')
            for part in parts:
                if int(part) > 255:
                    return "Error: Invalid IP address"
            ip_address = target
            hostname = target
        else:
            # Try to resolve hostname
            ip_address = socket.gethostbyname(target)
            hostname = target
    except socket.gaierror:
        # Invalid hostname
        if is_ip:
            return "Error: Invalid IP address"
        else:
            return "Error: Invalid hostname"
    except Exception:
        return "Error: Invalid hostname"
    
    # Scan ports in the given range
    for port in range(port_range[0], port_range[1] + 1):
        try:
            # Create a socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)  # Set timeout to 1 second
            
            # Try to connect
            result = sock.connect_ex((ip_address, port))
            
            if result == 0:
                # Port is open
                open_ports.append(port)
            
            sock.close()
        except socket.error:
            continue
        except Exception:
            continue
    
    # Return results
    if not verbose:
        return open_ports
    else:
        # Verbose mode - return formatted string
        output = f"Open ports for {hostname} ({ip_address})\n"
        output += "PORT     SERVICE\n"
        
        for port in open_ports:
            service = ports_and_services.get(port, "unknown")
            output += f"{port:<9}{service}\n"
        
        return output.rstrip()  # Remove trailing newline