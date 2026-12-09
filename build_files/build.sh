#!/bin/bash
# Runs once inside the Containerfile build. Everything that makes the base
# image into Ultima OS happens here.
set -ouex pipefail

### Files: wallpapers, Plasma themes and layouts, services, scripts
cp -avf /ctx/system_files/. /
chmod 0755 /usr/bin/ultima-layout /usr/bin/ultima-flatpak-setup /usr/bin/ultima-welcome \
    /usr/bin/ultima-assistant /usr/bin/ultima-ai-setup /usr/bin/ultima-exe /usr/bin/ultima-hw-tune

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
dnf5 install -y --skip-unavailable \
    git git-lfs gh \
    gcc gcc-c++ make cmake ninja-build gdb \
    python3-pip python3-devel pipx \
    nodejs npm \
    golang rust cargo \
    java-latest-openjdk-devel java-21-openjdk-devel maven \
    okular gwenview ark kate kcalc \
    sqlite \
    android-tools \
    gamescope gamemode mangohud \
    fastfetch \
    libva-intel-driver thermald \
    kdialog \
    kvantum \
    rsms-inter-fonts \
    plasma-systemmonitor \
    spectacle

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

### Icons and app menus pick up the new files
gtk-update-icon-cache -f /usr/share/icons/hicolor 2>/dev/null || true

### Services
# Adds Flathub and installs the default apps (Bottles, Firefox, ...) on first boot
systemctl enable ultima-flatpak-setup.service
# Starts the local AI and downloads a model sized for the PC on first boot
# (Ollama itself is a quadlet in /usr/share/containers/systemd and starts on its own)
systemctl enable ultima-ai-setup.service
systemctl enable ultima-hw-tune.service
