# Testing Ultima OS on real laptops

Virtual machines can't test Wi-Fi, sleep, webcams or fingerprint readers, so real laptops are the most useful test there is.

## How to test

1. Write the installer ISO to a USB stick with [Fedora Media Writer](https://fedoraproject.org/workstation/download) or [balenaEtcher](https://etcher.balena.io). Boot keys for each brand are in [hardware.md](hardware.md).
2. Install Ultima OS (or run the live installer only to check booting).
3. Open **Hardware Check** and press **Share with the Ultima team**. It copies a report and opens a GitHub form; paste it there. Nothing is sent until you press *Create*.
4. Check these by hand and note them in the form:
   - Close the lid, wait 30 seconds, open it: does it wake, with Wi-Fi and sound back?
   - Headphone jack and microphone
   - HDMI and USB-C displays
   - Brightness, volume and keyboard-light keys
   - Webcam in a video call
   - Battery time compared with Windows

## Priority machines

| Brand | Models | Why |
| --- | --- | --- |
| HP | EliteBook 840 G5 to G10, ProBook 450, Pavilion 15 | Most common in offices and universities in Kenya |
| Dell | Latitude 5000/7000, Inspiron 15 | Common second-hand |
| Lenovo | ThinkPad T480, T14, X1 Carbon, IdeaPad 3 | Good Linux support; good baseline |
| Older | Any Intel 4th to 7th gen with 4 GB | Tests light mode |

Known problem areas on all Linux systems: Intel IPU6 webcams (some 2022+ laptops), some Synaptics and Goodix fingerprint readers, and Broadcom Wi-Fi on older HP models.
