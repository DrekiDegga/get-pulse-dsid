# get-pulse-dsid

A small Python helper that opens a real Chromium/Chrome window so you can complete a Pulse / Ivanti Connect Secure (or similar) web login — including YubiKey / WebAuthn / Duo — then extracts the `DSID` session cookie and prints a ready-to-run `openconnect` command.

This is useful when the official client is outdated, unavailable for your distribution, or when you prefer the open-source `openconnect` client.

## Features

- Uses a full Chromium/Chrome browser (WebAuthn / YubiKey works)
- Distro-agnostic: no hard-coded paths or package versions
- Prints a copy-pasteable `openconnect` command
- Optional direct launch if run as root

## Requirements

- Python 3.8 or newer
- `openconnect` (from your distribution packages)
- A Chromium-based browser: Chromium, Chromium-browser, or Google Chrome
- `selenium` Python package

## Installation

```bash
# Clone or download this repository
git clone https://github.com/YOUR_USERNAME/get-pulse-dsid.git
cd get-pulse-dsid

# Install the Python dependency
pip install --user -r requirements.txt
# or: python3 -m pip install --user selenium
```

Make the script executable (optional):

```bash
chmod +x get-pulse-dsid.py
```

## Installing the browser

The script auto-detects the first available binary among:
`chromium`, `chromium-browser`, `google-chrome`, `google-chrome-stable`, `chrome`

### Common distributions

**Fedora / RHEL / CentOS Stream / Rocky / Alma**
```bash
sudo dnf install chromium
# or: sudo dnf install google-chrome-stable   # after adding Google's repo
```

**Debian / Ubuntu / Linux Mint / Pop!_OS**
```bash
sudo apt update
sudo apt install chromium-browser
# or install Google Chrome from https://www.google.com/chrome/
```

**Arch Linux / Manjaro**
```bash
sudo pacman -S chromium
```

**openSUSE**
```bash
sudo zypper install chromium
```

**Other**
Install Chromium or Google Chrome through your normal package manager or from the official site. As long as one of the binary names above is on your `PATH`, the script will find it.

## Usage

```bash
# Default (UTK example)
python3 get-pulse-dsid.py

# Or supply your own portal URL
python3 get-pulse-dsid.py https://vpn.example.edu
```

1. A Chromium window opens to the login page.
2. Complete the entire login flow (NetID, password, Duo, YubiKey, etc.).
3. Once the `DSID` cookie appears, the window closes and the script prints:

```text
sudo openconnect --protocol=nc -C 'DSID=long-cookie-value' https://your.vpn
```

Copy and run that command (it needs root / sudo).

### Notes

- The cookie is short-lived. Use it promptly.
- `--protocol=nc` is the most compatible mode for most Pulse/Ivanti servers after a web login. You can try `--protocol=pulse` if needed.
- If you run the script as root, it will offer to launch `openconnect` for you automatically.

## Troubleshooting

**"Could not find Chromium or Google Chrome"**
- Install a Chromium-based browser and ensure its binary is on your `PATH`.
- Run `which chromium chromium-browser google-chrome` to verify.

**Browser opens but YubiKey is not recognized**
- Make sure you are using the system Chromium/Chrome, not a snap/flatpak sandbox that blocks USB devices.
- On some systems you may need to run with appropriate udev rules or as a user that can access the USB device.

**Timed out waiting for DSID**
- The login did not complete successfully, or the cookie has a different name.
- Check the browser window for errors and try again.

**openconnect fails after using the cookie**
- Confirm you are using the exact command printed by the script.
- Some servers require additional flags (`--useragent`, `--os`, etc.). See `openconnect --help`.

## License

MIT — see [LICENSE](LICENSE) if present, or use freely.

## Contributing

Issues and pull requests are welcome. The goal is to stay simple, distro-agnostic, and low-maintenance.
