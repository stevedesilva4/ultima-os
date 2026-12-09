#!/bin/bash
# Runs once inside the Containerfile build. Everything that makes the base
# image into Ultima OS happens here.
set -ouex pipefail

### Files: wallpapers, Plasma themes and layouts, services, scripts
cp -avf /ctx/system_files/. /
chmod 0755 /usr/bin/ultima-layout /usr/bin/ultima-flatpak-setup /usr/bin/ultima-welcome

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

### Packages from the Fedora repos
dnf5 install -y --skip-unavailable \
    fastfetch \
    kdialog \
    kvantum \
    rsms-inter-fonts \
    plasma-systemmonitor \
    spectacle

### Login screen: the Breeze theme with the dark Ultima wallpaper
if [ -d /usr/share/sddm/themes/breeze ]; then
    printf '[General]\nbackground=/usr/share/wallpapers/Ultima/contents/images_dark/3840x2160.jpg\n' \
        > /usr/share/sddm/themes/breeze/theme.conf.user
fi

### Icons and app menus pick up the new files
gtk-update-icon-cache -f /usr/share/icons/hicolor 2>/dev/null || true

### Services
# Adds Flathub and installs the default apps (Bottles, Firefox, ...) on first boot
systemctl enable ultima-flatpak-setup.service
