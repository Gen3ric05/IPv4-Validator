import re


def is_valid_ipv4(ip):
    # Regular expression pattern for a valid IPv4 address
    pattern = r'^(\d{1,3}\.){3}\d{1,3}$'

    # Check if the pattern matches
    if re.match(pattern, ip):
        # Split the IP address into its components
        octets = ip.split('.')

        # Check if each octet is in the valid range
        for octet in octets:
            if not (0 <= int(octet) <= 255):
                return False

            # Check for leading zeros
            if len(octet) > 1 and octet[0] == '0':
                return False

        return True

    return False


# Example usage
ip_address = input("Enter an IPv4 address: ")
if is_valid_ipv4(ip_address):
    print(f"{ip_address} is a valid IPv4 address.")
else:
    print(f"{ip_address} is not a valid IPv4 address.")

