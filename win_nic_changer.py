import subprocess


def run_netsh(args):
    result = subprocess.run(["netsh", *args], check=False, capture_output=True, text=True)
    if result.stdout.strip():
        print(result.stdout.strip())
    if result.returncode != 0 and result.stderr.strip():
        print("Error:", result.stderr.strip())
    return result.returncode == 0


def main():
    print("=== Windows NIC Settings Changer ===\n")
    print("Available network adapters:")
    run_netsh(["interface", "show", "interface"])

    nic = ""
    while not nic:
        nic = input("\nEnter network adapter name (e.g. Ethernet): ").strip()

    mode = ""
    while mode not in ("dhcp", "static"):
        mode = input("Choose mode (dhcp / static): ").strip().lower()

    if mode == "dhcp":
        print(f"\nSwitching '{nic}' to DHCP...")
        run_netsh(["interface", "ipv4", "set", "address", f"name={nic}", "source=dhcp"])
        run_netsh(["interface", "ipv4", "set", "dnsservers", f"name={nic}", "source=dhcp"])
    else:
        ip = ""
        while not ip:
            ip = input("IPv4 address (e.g. 192.168.1.50): ").strip()
        mask = input("Subnet mask [255.255.255.0]: ").strip() or "255.255.255.0"
        gateway = input("Default gateway (leave empty to skip): ").strip()
        dns1 = input("Primary DNS (e.g. 1.1.1.1, leave empty to skip): ").strip()
        dns2 = input("Secondary DNS (e.g. 8.8.8.8, leave empty to skip): ").strip()

        print(f"\nApplying static IP settings to '{nic}'...")
        addr_cmd = [
            "interface",
            "ipv4",
            "set",
            "address",
            f"name={nic}",
            "source=static",
            f"address={ip}",
            f"mask={mask}",
        ]
        if gateway:
            addr_cmd.append(f"gateway={gateway}")
        run_netsh(addr_cmd)

        if dns1:
            run_netsh(
                [
                    "interface",
                    "ipv4",
                    "set",
                    "dnsservers",
                    f"name={nic}",
                    "source=static",
                    f"address={dns1}",
                    "primary",
                ]
            )
            if dns2:
                run_netsh(
                    [
                        "interface",
                        "ipv4",
                        "add",
                        "dnsservers",
                        f"name={nic}",
                        f"address={dns2}",
                        "index=2",
                    ]
                )

    print(f"\nUpdated configuration for '{nic}':")
    run_netsh(["interface", "ipv4", "show", "config", f"name={nic}"])


if __name__ == "__main__":
    main()
