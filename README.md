# win-nic-settings-changer

Simple Python script that changes Windows IPv4 network adapter settings (**DHCP** or **Static IP**) using the built-in `netsh` command.

## What It Does

1. Shows a list of available Windows network adapters.
2. Asks you to enter the adapter name (for example `Ethernet` or `Wi-Fi`).
3. Lets you choose between `dhcp` and `static`:
   - **DHCP**: sets IPv4 address and DNS servers to automatic (DHCP).
   - **Static**: asks for IPv4 address, subnet mask, default gateway, and DNS servers, then applies them.
4. Prints the updated adapter configuration.

## Requirements

- Windows 10 / 11
- Python 3
- Run Command Prompt or PowerShell **as Administrator** (changing network settings requires admin rights).

## Usage

Open PowerShell or Command Prompt **as Administrator** and run:

```powershell
python win_nic_changer.py
```
