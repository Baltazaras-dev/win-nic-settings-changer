# win-nic-settings-changer

A simple Python script that changes Windows network settings (**Automatic / DHCP** or **Manual / Static IP & DNS**) from one text window—without digging through buried Windows Control Panel menus.

---

## Step-by-Step Guide (No IT Experience Needed)

### Step 1: Open PowerShell as Administrator

1. Press the **Windows key** on your keyboard (or click the **Start** button at the bottom of the screen).
2. Type **`PowerShell`** *(do not press Enter yet)*.
3. Look at **Windows PowerShell** (or **Terminal**) in the search results, **right-click** it, and choose **Run as administrator**.
4. When Windows asks *"Do you want to allow this app to make changes to your device?"*, click **Yes**.

*(A dark blue or black window will open—this is where you paste the commands below. Right-clicking inside the window pastes copied text.)*

---

### Step 2: Make Sure Python Is Installed (First Time Only)

Copy and paste this command, then press **Enter**:

```powershell
python --version
```

- If you see something like `Python 3.12.x`, you are ready—skip to **Step 3**.
- If it says Python is not found (or opens the Microsoft Store), close the Store and run this command in the PowerShell window:

```powershell
winget install -e --id Python.Python.3.12 --accept-source-agreements --accept-package-agreements
```

Wait until it says **Successfully installed**, then **close** the PowerShell window and open it again using **Step 1**.

---

### Step 3: Move to Your User Folder and Download the Script

When you open PowerShell as Administrator, it starts inside `C:\Windows\System32`—a protected Windows system folder where saving files fails with **Permission denied**. Switch to your personal user folder first:

```powershell
cd ~
```

Now copy and paste this line to download the script and press **Enter**:

```powershell
curl.exe -L https://raw.githubusercontent.com/Baltazaras-dev/win-nic-settings-changer/main/win_nic_changer.py -o win_nic_changer.py
```

---

### Step 4: Run the Script

*(If you closed and reopened PowerShell as Administrator, run `cd ~` first to return to your user folder.)*

Type this and press **Enter**:

```powershell
python win_nic_changer.py
```

The script will show a table of your network connections, for example:

```text
Admin State    State          Type             Interface Name
-------------------------------------------------------------------------
Enabled        Connected      Dedicated        Ethernet
Enabled        Disconnected   Dedicated        Wi-Fi
```

Now follow the questions on screen:

1. **Enter network adapter name:**
   - Look at the right column (`Interface Name`) for the one that says **Connected**.
   - Type that exact name (usually `Ethernet` for a cable or `Wi-Fi` for wireless) and press **Enter**.
2. **Choose mode (`dhcp` / `static`):**
   - Type **`dhcp`** if you want Windows to get its IP and DNS automatically from the router *(best for fixing broken settings)*.
   - Type **`static`** if you were given specific numbers to enter.

#### Option A: Automatic (`dhcp`)
Just type `dhcp` and press **Enter**. The script switches both your IP address and DNS back to automatic and displays the updated settings.

#### Option B: Manual (`static`)
Type `static` and press **Enter**, then fill in the numbers one by one:

| Question on Screen | What to Type | Example |
| :--- | :--- | :--- |
| `IPv4 address` | The IP address given to you | `192.168.1.50` |
| `Subnet mask [255.255.255.0]` | Just press **Enter** for the default, or type the mask given to you | `255.255.255.0` |
| `Default gateway` | Your router's IP address | `192.168.1.1` |
| `Primary DNS` | Main DNS server *(or press **Enter** to keep current)* | `1.1.1.1` |
| `Secondary DNS` | Backup DNS server *(or press **Enter** to skip)* | `8.8.8.8` |

When it finishes, it automatically prints your new network configuration so you can confirm the numbers match.

---

## Troubleshooting

- **Internet stopped working after entering a static IP?**
  Run `python win_nic_changer.py` again, type the same adapter name (e.g. `Ethernet` or `Wi-Fi`), and type **`dhcp`**. That immediately resets everything back to automatic.
- **Getting `Permission denied` when downloading, or `can't open file` when running?**
  Opening PowerShell as Administrator puts you in `C:\Windows\System32`, which blocks saving files (especially on managed/school PCs). Run `cd ~` to switch to your user home folder (`C:\Users\<YourName>`), then download and run the script from there.
- **Getting "Access is denied" or "The requested operation requires elevation"?**
  You need Administrator rights to change network settings. Close the window and repeat **Step 1** using **Run as administrator**.
