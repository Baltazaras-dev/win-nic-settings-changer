import subprocess

print("=== Windows NIC Settings Changer ===\n")
subprocess.run(["netsh", "interface", "show", "interface"], check=False)

nic = ""
while not nic:
    nic = input("Enter network adapter name (e.g. Ethernet): ").strip()

mode = ""
while mode not in ("dhcp", "static"):
    mode = input("Choose mode (dhcp / static): ").strip().lower()

if mode == "dhcp":
    print(f"\nSwitching '{nic}' to DHCP...")
    subprocess.run(
        ["netsh", "interface", "ipv4", "set", "address", f"name={nic}", "source=dhcp"],
        check=False,
    )
    subprocess.run(
        ["netsh", "interface", "ipv4", "set", "dnsservers", f"name={nic}", "source=dhcp"],
        check=False,
    )
else:
    ip = ""
    while not ip:
        ip = input("IPv4 address (e.g. 192.168.1.50): ").strip()

    mask = input("Subnet mask [255.255.255.0]: ").strip() or "255.255.255.0"

    gateway = ""
    while not gateway:
        gateway = input("Default gateway (e.g. 192.168.1.1): ").strip()

    dns1 = input("Primary DNS (e.g. 1.1.1.1, leave empty to skip): ").strip()
    dns2 = input("Secondary DNS (e.g. 8.8.8.8, leave empty to skip): ").strip()

    print(f"\nApplying static IP settings to '{nic}'...")
    subprocess.run(
        [
            "netsh",
            "interface",
            "ipv4",
            "set",
            "address",
            f"name={nic}",
            "source=static",
            f"address={ip}",
            f"mask={mask}",
            f"gateway={gateway}",
        ],
        check=False,
    )

    if dns1:
        subprocess.run(
            [
                "netsh",
                "interface",
                "ipv4",
                "set",
                "dnsservers",
                f"name={nic}",
                "source=static",
                f"address={dns1}",
                "primary",
            ],
            check=False,
        )
        if dns2:
            subprocess.run(
                [
                    "netsh",
                    "interface",
                    "ipv4",
                    "add",
                    "dnsservers",
                    f"name={nic}",
                    f"address={dns2}",
                    "index=2",
                ],
                check=False,
            )

print(f"\nUpdated configuration for '{nic}':")
subprocess.run(["netsh", "interface", "ipv4", "show", "config", f"name={nic}"], check=False)
