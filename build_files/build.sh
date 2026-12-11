#!/bin/bash
# Runs once inside the Containerfile build. Everything that makes the base
# image into Ultima OS happens here.
set -ouex pipefail

### Files: wallpapers, Plasma themes and layouts, services, scripts
cp -avf /ctx/system_files/. /
chmod 0755 /usr/bin/ultima-layout /usr/bin/ultima-flatpak-setup /usr/bin/ultima-welcome \
    /usr/bin/ultima-assistant /usr/bin/ultima-ai-setup /usr/bin/ultima-exe /usr/bin/ultima-hw-tune \
    /usr/bin/ultima-space /usr/bin/ultima-timetravel /usr/bin/ultima-run /usr/bin/ultima-coach \
    /usr/bin/ultima-handoff /usr/bin/ultima-find /usr/bin/ultima-welcome-classic \
    /usr/bin/ultima-gamecenter /usr/bin/ultima-seclab /usr/bin/ultima-devcenter /usr/bin/ultima-hwcheck

### Branding: the name shown in Settings, the boot menu and `fastfetch`
sed -i \
    -e 's/^NAME=.*/NAME="Ultima OS"/' \
    -e 's/^PRETTY_NAME=.*/PRETTY_NAME="Ultima OS (Fedora '"$(rpm -E %fedora)"')"/' \
    -e 's/^DEFAULT_HOSTNAME=.*/DEFAULT_HOSTNAME="ultima"/' \
    -e 's|^HOME_URL=.*|HOME_URL="https://github.com/stevedesilva4/ultima-os"|' \
    /usr/lib/os-release
grep -q '^VARIANT_ID=' /usr/lib/os-release \
    && sed -i 's/^VARIANT_ID=.*/VARIANT_ID=ultima/' /usr/lib/os-release \
    || echo 'VARIANT_ID=ultima' >> /usr/lib/os-release
grep -q '^DEFAULT_HOSTNAME=' /usr/lib/os-release \
    || echo 'DEFAULT_HOSTNAME="ultima"' >> /usr/lib/os-release

### Mac edition (ARM): Google Chrome has no ARM build for Linux, so the
# taskbar pins Chromium there instead.
if [ "$(uname -m)" = aarch64 ]; then
    find /usr/share/plasma/look-and-feel -name '*.js' -exec \
        sed -i 's/com\.google\.Chrome\.desktop/org.chromium.Chromium.desktop/g' {} +
fi

### Packages from the Fedora repos
# Desktop extras, plus developer tools that work best on the system itself
# (compilers and runtimes; editors and IDEs come from Flathub on first boot).
# Every list is checked after the install and anything missing is printed in
# the build log, so a renamed package never disappears silently.
PKGS_DESKTOP="okular gwenview ark kate kcalc spectacle plasma-systemmonitor plasma-firewall
    fastfetch kdialog kvantum kde-connect python3-pyqt6 python3-dbus rsync perl-Image-ExifTool
    waydroid distrobox thermald libva-intel-driver glibc-langpack-sw
    rsms-inter-fonts jetbrains-mono-fonts-all google-noto-emoji-fonts"
PKGS_GAMING="gamescope gamemode mangohud vkBasalt goverlay steam-devices game-devices-udev
    piper libratbag-ratbagd vulkan-tools"
PKGS_DEV="git git-lfs gh gcc gcc-c++ clang llvm lldb make cmake ninja-build gdb valgrind strace ltrace
    python3-pip python3-devel pipx python3-virtualenv nodejs npm golang rust cargo
    java-latest-openjdk-devel maven dotnet-sdk-8.0 php-cli ruby lua
    sqlite postgresql android-tools podman-compose podman-docker
    neovim tmux btop htop jq yq ripgrep fd-find bat ShellCheck httpie"
PKGS_SECURITY="nmap nmap-ncat wireshark tcpdump masscan ettercap hping3 socat mtr whois bind-utils
    traceroute wireguard-tools openvpn iw aircrack-ng john hashcat hydra nikto sqlmap
    binwalk rizin testdisk sleuthkit lynis clamav clamav-update mokutil"
# shellcheck disable=SC2086
dnf5 install -y --skip-unavailable --skip-broken $PKGS_DESKTOP $PKGS_GAMING $PKGS_DEV $PKGS_SECURITY
# shellcheck disable=SC2086
for p in $PKGS_DESKTOP $PKGS_GAMING $PKGS_DEV $PKGS_SECURITY; do
    rpm -q --whatprovides "$p" >/dev/null 2>&1 || echo "NOT INSTALLED (not in the repos for this Fedora): $p"
done

### Ultima's own names and icons for the built-in apps (Files, Store, ...)
# Only the main [Desktop Entry] is changed, so right-click actions keep their names.
python3 - <<'PY'
import glob, os, re
APPS = {  # desktop file: (English name, Kiswahili name, icon)
    "org.kde.dolphin": ("Files", "Faili", "ultima-files"),
    "org.kde.discover": ("Ultima Store", "Duka la Ultima", "ultima-store"),
    "org.kde.konsole": ("Terminal", "Kituo cha Amri", "ultima-terminal"),
    "systemsettings": ("Settings", "Mipangilio", "ultima-settings"),
    "org.kde.plasma-systemmonitor": ("Task Manager", "Kidhibiti cha Kazi", "ultima-taskmanager"),
    "org.kde.gwenview": ("Photos", "Picha", "ultima-photos"),
    "org.kde.okular": ("Documents", "Nyaraka", "ultima-documents"),
    "org.kde.kate": ("Text Editor", "Kihariri cha Maandishi", "ultima-texteditor"),
    "org.kde.ark": ("Archives", "Kumbukumbu", "ultima-archives"),
    "org.kde.kcalc": ("Calculator", "Kikokotoo", "ultima-calculator"),
    "org.kde.spectacle": ("Screenshot", "Picha ya Skrini", "ultima-screenshot"),
}
for base, (name, sw, icon) in APPS.items():
    path = f"/usr/share/applications/{base}.desktop"
    if not os.path.exists(path):
        print("rename skipped, not installed:", base); continue
    head, sep, rest = open(path, encoding="utf-8").read().partition("\n[Desktop Action")
    lines = [l for l in head.split("\n") if not re.match(r"Name\[(en|en_\w+|sw)\]=", l)]
    out = []
    for l in lines:
        if l.startswith("Name="):
            out += [f"Name={name}", f"Name[sw]={sw}"]
        elif l.startswith("Icon="):
            out.append(f"Icon={icon}")
        else:
            out.append(l)
    open(path, "w", encoding="utf-8").write("\n".join(out) + sep + rest)
    print("renamed", base, "->", name)
PY

### Liquid glass: Better Blur DX, a KWin blur with refraction (COPR)
# It replaces KWin's own blur, so that is turned off when it installs. If the
# COPR has no build for this Fedora yet, the image keeps the normal blur.
mkdir -p /usr/share/ultima
if dnf5 -y copr enable infinality/kwin-effects-better-blur-dx \
    && dnf5 -y install kwin-effects-better-blur-dx; then
    so=$(rpm -ql kwin-effects-better-blur-dx | grep -E '/kwin/effects/plugins/[^/]+\.so$' | head -n1 || true)
    if [ -n "$so" ]; then
        effect=$(basename "$so" .so)
        echo "$effect" > /usr/share/ultima/glass-effect-id
        sed -i "s/^blurEnabled=true/blurEnabled=false\n${effect}Enabled=true/" /etc/xdg/kwinrc
        # Logged so the refraction setting names can be checked in the build log
        grep -aoE '[A-Za-z]*([Rr]efract|[Bb]lur[A-Z])[A-Za-z]*' "$so" | sort -u | head -n 60 || true
    fi
else
    echo "WARNING: Better Blur DX not available; keeping the built-in blur."
fi
dnf5 -y copr disable infinality/kwin-effects-better-blur-dx || true

### Login screen: the Breeze theme with the dark Ultima wallpaper
if [ -d /usr/share/sddm/themes/breeze ]; then
    printf '[General]\nbackground=/usr/share/wallpapers/Ultima/contents/images_dark/3840x2160.jpg\n' \
        > /usr/share/sddm/themes/breeze/theme.conf.user
fi

### Boot screen: the Ultima logo (Plymouth two-step, spinner images from Fedora)
if [ -d /usr/share/plymouth/themes/spinner ]; then
    for f in /usr/share/plymouth/themes/spinner/*.png; do
        [ "$(basename "$f")" = watermark.png ] || cp -n "$f" /usr/share/plymouth/themes/ultima/
    done
    plymouth-set-default-theme ultima
    # Rebuild the initramfs so the new theme shows from the first second of boot
    KVER=$(ls /usr/lib/modules | sort -V | tail -n1)
    dracut --no-hostonly --kver "$KVER" --reproducible --add ostree -f "/usr/lib/modules/$KVER/initramfs.img" \
        || echo "WARNING: initramfs rebuild failed; boot screen updates on the next kernel"
    chmod 0600 "/usr/lib/modules/$KVER/initramfs.img"
fi

### Universal search: towns and cities of the world (GeoNames, CC BY 4.0), so
# "photos from Mombasa" can be matched against where a photo was taken.
if curl -fsSL --retry 3 -o /tmp/cities.zip https://download.geonames.org/export/dump/cities15000.zip; then
    python3 - <<'PY'
import zipfile
rows = []
with zipfile.ZipFile("/tmp/cities.zip") as z:
    for line in z.read("cities15000.txt").decode("utf-8").splitlines():
        f = line.split("\t")
        rows.append((int(f[14] or 0), f"{f[1]}\t{f[4]}\t{f[5]}\t{f[8]}"))
        if f[2] != f[1]:
            rows.append((int(f[14] or 0), f"{f[2]}\t{f[4]}\t{f[5]}\t{f[8]}"))
rows.sort(key=lambda r: -r[0])   # bigger places win when names repeat
open("/usr/share/ultima/cities.tsv", "w", encoding="utf-8").write("\n".join(r[1] for r in rows) + "\n")
PY
    rm -f /tmp/cities.zip
    echo "cities: $(wc -l < /usr/share/ultima/cities.tsv)"
else
    echo "WARNING: city list not downloaded; search uses its small built-in list"
fi

### Handoff: let phones running KDE Connect reach this PC
firewall-offline-cmd --add-service=kdeconnect 2>/dev/null || true

### Icons and app menus pick up the new files
gtk-update-icon-cache -f /usr/share/icons/hicolor 2>/dev/null || true

### Privacy: Fedora's anonymous "countme" ping is turned off, so Ultima OS
# sends no usage data at all (see site/privacy.html)
systemctl mask rpm-ostree-countme.timer 2>/dev/null || true

### Automatic updates: check daily and stage the new image, applied at the
# next restart (never a surprise reboot). Universal Blue images already ship
# their own updater (uupd); Fedora-based editions use rpm-ostree's timer.
if [ -e /usr/lib/systemd/system/uupd.timer ]; then
    systemctl enable uupd.timer || true
elif [ -e /usr/lib/systemd/system/rpm-ostreed-automatic.timer ]; then
    if grep -q '^#\?AutomaticUpdatePolicy=' /etc/rpm-ostreed.conf 2>/dev/null; then
        sed -i 's/^#\?AutomaticUpdatePolicy=.*/AutomaticUpdatePolicy=stage/' /etc/rpm-ostreed.conf
    else
        printf '[Daemon]\nAutomaticUpdatePolicy=stage\n' >> /etc/rpm-ostreed.conf
    fi
    systemctl enable rpm-ostreed-automatic.timer || true
fi

### Services
# Adds Flathub and installs the default apps (Bottles, Firefox, ...) on first boot
systemctl enable ultima-flatpak-setup.service
# Starts the local AI and downloads a model sized for the PC on first boot
# (Ollama itself is a quadlet in /usr/share/containers/systemd and starts on its own)
systemctl enable ultima-ai-setup.service
systemctl enable ultima-hw-tune.service
# Time Travel: save a version of each user's files every hour
systemctl --global enable ultima-timetravel.timer
