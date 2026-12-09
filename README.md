# Ultima OS

A desktop operating system that is **polished** like macOS, **familiar** like Windows and **open** like Linux.

Ultima is built on [Fedora Atomic](https://fedoraproject.org/atomic-desktops/) with KDE Plasma 6. The whole OS is defined in one `Containerfile` and rebuilt by GitHub Actions. Installed machines update atomically and can roll back to the previous version.

## What's in it

| | |
| --- | --- |
| **Two layouts** | *Polished*: a top bar, a centered floating dock and window buttons on the left (the default). *Familiar*: one taskbar with a start menu and window buttons on the right. Switch any time with `ultima-layout polished` or `ultima-layout familiar`, or under System Settings › Global Theme. |
| **Windows apps** | Bottles (Wine) is installed on first boot, so `.exe` installers run like they do on Windows. Steam's Proton handles games. |
| **Apps** | Flathub is enabled, and Firefox, LibreOffice, VLC and Flatseal are installed on first boot. |
| **Look** | The Ultima wallpaper in light and dark versions, a blue accent, blur and gentle animations. |
| **Updates** | `bootc upgrade` or Discover pulls the newest image from `ghcr.io/stevedesilva4/ultima-os`. |

## Layout of this repo

```
Containerfile                 the OS definition
build_files/build.sh          everything that turns Fedora Kinoite into Ultima
system_files/                 files copied into the OS as-is
  etc/xdg/                    system defaults (theme, accent, window buttons)
  usr/share/plasma/look-and-feel/   the Polished and Familiar layouts
  usr/share/wallpapers/Ultima/      wallpaper (made by tools/make-wallpaper.py)
  usr/bin/ultima-layout       layout switcher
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
| 2 | Branded alpha: themes, installer, Flatpak by default | |
| 3 | Ultima Shell: our own dock, top bar, launcher and settings in QML | |
| 4 | Windows familiarity: start menu mode, shortcuts, `.exe` support | |
| 5 | Public beta | |
| 1.0 | Polished release | |
