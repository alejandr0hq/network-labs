# Made by: alejandr0hq

import ipaddress

print("==============================")
print("     IPv4 SUBNET CALCULATOR   ")
print("==============================")

# Ask the user for an IP address
ip = input("Enter an IPv4 address: ")

# Ask the user for the CIDR prefix
prefix = input("Enter the CIDR prefix: ")

try:
    # Create the network
    network = ipaddress.ip_network(f"{ip}/{prefix}", strict=False)

    # Calculate the broadcast address
    broadcast = network.broadcast_address

    # Calculate usable hosts
    total_hosts = network.num_addresses - 2

    # Display results
    print("\n========== RESULTS ==========")
    print(f"IP Address:       {ip}")
    print(f"Subnet Mask:      {network.netmask}")
    print(f"Network Address:  {network.network_address}")
    print(f"Broadcast:        {broadcast}")
    print(f"Usable Hosts:     {total_hosts}")

    if network.prefixlen <= 30:
        first_host = network.network_address + 1
        last_host = broadcast - 1

        print(f"First Host:       {first_host}")
        print(f"Last Host:        {last_host}")

except ValueError as error:
    print(f"\nError: {error}")
