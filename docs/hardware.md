# Which PCs and laptops run Ultima OS

| | |
|---|---|
| **Processor** | Intel Core 4th gen (2013, e.g. i5-4300U) or newer, or any AMD Ryzen. Older AMD A-series also boot. |
| **Memory** | 4 GB works. 8 GB or more is recommended for the local AI assistant. |
| **Storage** | 64 GB or more (SSD recommended). |
| **Firmware** | UEFI (with or without Secure Boot) or legacy BIOS. |
| **Apple-chip Macs** | Use the Mac edition in UTM, see [mac.md](mac.md). |

Every installer build is boot-tested automatically on an emulated Intel 4th gen
laptop with 4 GB in legacy BIOS mode, and an Intel 8th gen laptop with 8 GB in UEFI mode.

## Light mode for older laptops

Ultima checks the PC at every start. Laptops with an Intel 4th to 7th gen
processor, an older AMD chip or less than 6 GB of memory get **light mode**: no
glass blur, faster animations and, under 6 GB, no local AI download (the
assistant still works with its built-in rules, or a cloud key).

To check or change it, open Terminal:

```
ultima-hw-tune --report    # what Ultima found
sudo ultima-hw-tune --full # turn on the full look anyway
sudo ultima-hw-tune --light
sudo ultima-hw-tune --auto # go back to automatic
```

Log out and back in after changing it.

## Booting the installer USB

| Laptop | Boot menu key | BIOS setup key |
|---|---|---|
| HP | **F9** (or Esc, then F9) | F10 |
| Dell | F12 | F2 |
| Lenovo | F12 (or the Novo button) | F1 or F2 |
| Acer | F12 (turn on "F12 Boot Menu" in setup first) | F2 |
| ASUS | Esc or F8 | F2 or Del |
| Toshiba / Dynabook | F12 | F2 |
| MSI | F11 | Del |

Press the key repeatedly right after switching the laptop on, then choose the USB stick.

**HP tips**
- 8th gen and newer HP laptops boot the USB with Secure Boot on. If it isn't listed, in BIOS setup (F10) open **Advanced › Boot Options** and turn on **USB Boot**.
- Some 4th to 6th gen HP laptops (ProBook and EliteBook 840/850 G1 to G3) default to legacy mode. Either works. UEFI is better if you'll keep Windows next to Ultima.
- If the screen stays black after choosing the USB, pick **Troubleshooting › Install in basic graphics mode** in the installer menu.

**Wi-Fi:** Intel, Realtek, MediaTek and Atheros Wi-Fi work out of the box. Some
older laptops have Broadcom Wi-Fi, which isn't supported yet. A cable, phone USB
tethering or a cheap USB Wi-Fi adapter works in the meantime.
