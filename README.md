# Ultima OS

A desktop operating system that is **polished** like macOS, **familiar** like Windows and **open** like Linux.

**Runs on:** Intel Core 4th gen (2013) or newer and AMD Ryzen PCs and laptops, with 4 GB of memory or more, in UEFI or legacy BIOS mode. Older laptops get an automatic light mode. Apple-chip Macs (M1 to M5) run the Mac edition in UTM. See [docs/hardware.md](docs/hardware.md) and [docs/mac.md](docs/mac.md).

Ultima is built on [Fedora Atomic](https://fedoraproject.org/atomic-desktops/) with KDE Plasma 6. The whole OS is defined in one `Containerfile` and rebuilt by GitHub Actions. Installed machines update atomically and can roll back to the previous version.

## What's in it

| | |
| --- | --- |
| **Three layouts** | *Ultima* (the default): a floating, centered taskbar with the start button, pinned apps, weather on the left and the tray on the right, in the style of the Windows 12 concepts. *Familiar*: the classic full-width taskbar with the start menu in the corner. *Polished*: a top bar and floating dock with window buttons on the left, like a Mac. On first login a welcome dialog asks which one you want. Switch any time with `ultima-layout ultima\|familiar\|polished`, the "Choose desktop layout" app, or System Settings › Global Theme. |
| **Windows habits** | Window buttons on the right, Win+E for files, Win+D for the desktop, Win+L to lock, Win+I for settings, Win+Shift+S for screenshots, Ctrl+Shift+Esc for the task manager, and drag a window to an edge to snap it. `.exe` and `.msi` files open in Bottles, and Word, Excel and PowerPoint files open in LibreOffice. |
| **Windows apps** | Bottles (Wine) is installed on first boot, so `.exe` installers run like they do on Windows. Steam's Proton handles games. |
| **Apps** | Flathub is enabled, and Firefox, LibreOffice, VLC and Flatseal are installed on first boot. |
| **Liquid glass** | Panels, menus and popups are clear glass that bends the wallpaper at its edges, drawn by the [Better Blur DX](https://github.com/xarblu/kwin-effects-better-blur-dx) KWin effect with refraction. The terminal is see-through too. If that effect has no build for the current Fedora yet, the image falls back to the normal KDE blur. |
| **Ultima Assistant** | Ask your PC to do things in plain words: "tidy my Downloads", "make it dark with a purple accent", "install VLC and GIMP", "make it look like classic Windows". It shows each step and asks before it installs software or moves files. Press **Meta+Space** for a quick pop-up, open *Ultima Assistant* to chat, or run `ultima-assistant "..."` in a terminal. The AI runs **on your PC** with [Ollama](https://ollama.com) (set up on first boot with a model sized for your memory, and it works offline). You can add your own Anthropic API key in `~/.config/ultima/anthropic-key` for harder requests. With no AI available it still understands common requests with built-in rules. `ultima-assistant --status` shows what it's using. |
| **Look** | The Ultima wallpaper in light and dark versions (also on the login screen), a teal accent and gentle animations. **Fonts:** Inter for the whole interface (made for screens, used by many modern operating systems and apps), JetBrains Mono for the terminal and code, and Noto Color Emoji. |
| **First-run setup** | *Welcome* walks through six short screens on first login, in English or Kiswahili: language, layout, look (theme, glass, accent), the assistant, extras (Kali toolbox, game overlay, Git setup) and a plain summary of what stays private. Run it again from *Ultima Setup*. |
| **Time Travel** | Every hour Ultima saves what changed in your files (unchanged files take no extra space). Right-click any file or folder › **Go back in time…** to pick a moment from its timeline, or open *Time Travel* to roll the whole system back. `ultima-timetravel list FILE` / `restore FILE TIME`. |
| **Spaces** | **Work**, **Gaming** and **Study**, each its own desktop with its own apps, wallpaper, light or dark look, notification rules and power mode. Switch from *Spaces*, the assistant ("time for study") or `ultima-space gaming`. Add your own in `~/.config/ultima/spaces/`. |
| **Search that understands you** | "the PDF John sent last week", "photos from Mombasa", "spreadsheets from March": Ultima works out the kind of file, the dates, where a photo was taken and who it involves, all on the PC. Ask the assistant or run `ultima-find "..." --open`. |
| **Run anything** | Double-click a Windows `.exe`, an Android `.apk` (Waydroid), an `.AppImage`, a `.deb` or an `.rpm`. Each runs in its own sandbox (a Wine bottle, an Android container, or a Distrobox container) and gets a start menu entry. |
| **Battery and speed coach** | *Coach* shows what's draining the battery or slowing the PC and fixes it in one tap: quit a runaway app, switch power mode, clear old caches, turn on light mode. |
| **Handoff** | Pair your Android phone or iPhone with KDE Connect. Share a page or file from the phone and it opens here; right-click a file › **Send to my phone**; the clipboard and music controls are shared. |
| **Windows installers** | Double-click an `.exe` or `.msi`: Ultima makes a Wine bottle, runs the installer and adds the program to the start menu and desktop, with a note when an app is known not to work. |
| **Games** | *Game Center* puts every store and emulator in one place: Steam (Proton), Heroic (Epic, GOG, Amazon), Lutris (Battle.net, EA app, Ubisoft Connect), Bottles, Prism Launcher (Minecraft), ProtonUp-Qt and Protontricks, plus RetroArch, PCSX2, RPCS3, PPSSPP, Dolphin, Cemu and melonDS. It toggles the MangoHud overlay and power mode, shows connected controllers, and has an honest *Will my game run?* check. GameMode, gamescope, vkBasalt and controller rules are built in. Games with kernel anti-cheat (Valorant, Fortnite, recent Call of Duty) don't run on any Linux; Game Center points to cloud gaming for those. See [docs/gaming.md](docs/gaming.md). NVIDIA users get `ultima-os-nvidia` with the driver built in. |
| **Ultima apps** | The built-in apps have Ultima names and icons: **Files**, **Ultima Store**, **Terminal**, **Settings**, **Task Manager**, **Photos**, **Documents**, **Text Editor**, **Archives**, **Calculator** and **Screenshot**, plus Ultima's own **Game Center**, **Dev Center**, **Security Lab**, **Hardware Check**, **Time Travel**, **Spaces**, **Coach**, **Handoff** and **Welcome**. Icons are drawn by `tools/make-app-icons.py`. |
| **Dev Center** | Python, Node.js, Go, Rust, Java, C and C++ (GCC and Clang), .NET, PHP, Ruby and Lua are installed, with Git, GitHub CLI, Podman (Docker-compatible), Neovim, tmux, ripgrep and more. *Dev Center* shows versions, sets up Git, SSH keys and GitHub sign-in, creates Ubuntu, Debian, Arch or Fedora containers, and starts PostgreSQL, MySQL, Redis or MongoDB for development in one click. VS Code, PyCharm, IntelliJ, Android Studio and Zed come from Flathub. |
| **Security Lab** | Nmap, Wireshark, tcpdump, Masscan, Ettercap, John the Ripper, hashcat, Hydra, Aircrack-ng, Rizin, binwalk and more are installed, with OWASP ZAP and Ghidra from Flathub; sqlmap and Nikto (not in Fedora) come with the Kali toolbox. *Security Lab* explains each tool, opens it with its help page, sets up packet capture and adds Kali Linux's full toolset in a container. It also checks the firewall and Secure Boot, scans Downloads with ClamAV and runs a Lynis audit. For authorised testing only. See [docs/security-lab.md](docs/security-lab.md). |
| **Hardware Check** | Tests Wi-Fi, Bluetooth, sound, camera, touchpad, fingerprint reader, battery health, sleep and Secure Boot, and writes a report you can share to help support more laptops. `ultima-hwcheck --report` in a terminal. See [docs/testing.md](docs/testing.md). |
| **Private by design** | No ads, no tracking, no usage data: Fedora's anonymous "countme" ping is switched off. See [site/privacy.html](site/privacy.html) and [SECURITY.md](SECURITY.md). |
| **Logo** | The Ultima swirl: two data streams wrapping into one circle, in teal, lime and magenta. Licensed from BrandCrowd. Files in `branding/`. |
| **Signed** | Every image is signed with Sigstore (keyless), so you can verify it came from this repo. Secure Boot works on the standard edition; the NVIDIA edition needs one key enrolled once. See [docs/secure-boot.md](docs/secure-boot.md). |
| **Updates** | `bootc upgrade` or Discover pulls the newest image from `ghcr.io/stevedesilva4/ultima-os`. |

## Layout of this repo

```
Containerfile                 the OS definition
build_files/build.sh          everything that turns Fedora Kinoite into Ultima
system_files/                 files copied into the OS as-is
  etc/xdg/                    system defaults (theme, accent, window buttons)
  usr/share/plasma/look-and-feel/   the Ultima, Familiar and Polished layouts
  usr/share/wallpapers/Ultima/      wallpaper (made by tools/make-wallpaper.py)
  usr/bin/ultima-layout       layout switcher
  usr/bin/ultima-welcome      first-login setup (PyQt; ultima-welcome-classic is the fallback)
  usr/bin/ultima-gamecenter, ultima-devcenter, ultima-seclab, ultima-hwcheck   Ultima's own apps
  usr/lib/ultima/ultima_ui.py shared look and translations for those apps
  usr/bin/ultima-flatpak-setup + its systemd service: first-boot apps
disk_config/                  settings for the ISO and the VM image
.github/workflows/            CI: build.yml (image), build-iso.yml (ISO + VM)
prototype/index.html          clickable web prototype of the desktop
```

## Build and try it

1. Every push to `main` runs **Build Ultima OS image** and publishes `ghcr.io/stevedesilva4/ultima-os:latest`.
2. Open the **Actions** tab, choose **Build installer ISO and VM image** and click **Run workflow**. In about 30 minutes it gives you two downloads:
   - `ultima-os-qcow2`: a ready-to-boot VM disk. Log in as `ultima` with password `ultima`, and change it straight away.
   - `ultima-os-anaconda-iso`: an installer for a VM or a spare PC.
3. Boot the qcow2 in GNOME Boxes, virt-manager or UTM. On Windows you can convert it for VirtualBox with `qemu-img convert -O vdi disk.qcow2 ultima.vdi`.

After the first image is published, go to the package page (your profile › Packages › ultima-os › Package settings) and set its visibility to **Public**. Installed machines can't download updates until you do.

### Already on a Fedora Atomic desktop?

```
sudo bootc switch ghcr.io/stevedesilva4/ultima-os:latest
systemctl reboot
```

## Web prototype

Open `prototype/index.html` in a browser to try the Ultima desktop without installing anything. You can open apps, drag windows, search with Ctrl+Space, switch layouts and "install" a Windows `.exe`. Use it to test ideas before building them into Plasma.

## Roadmap

| Milestone | What | Status |
| --- | --- | --- |
| 0 | Foundations: branded image, CI, ISO | in progress |
| 1 | Design system and web prototype | prototype started |
| 2 | Branded alpha: themes, installer, Flatpak by default | in progress |
| 3 | Ultima Shell: our own dock, top bar, launcher and settings in QML | |
| 4 | Windows familiarity: start menu mode, shortcuts, `.exe` support | in progress |
| 5 | Public beta | |
| 1.0 | Polished release | |
