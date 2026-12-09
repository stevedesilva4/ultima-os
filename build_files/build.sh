#!/bin/bash
# Runs once inside the Containerfile build. Everything that makes the base
# image into Ultima OS happens here.
set -ouex pipefail

### Files: wallpapers, Plasma themes and layouts, services, scripts
cp -avf /ctx/system_files/. /
chmod 0755 /usr/bin/ultima-layout /usr/bin/ultima-flatpak-setup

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
    kvantum

### Services
# Adds Flathub and installs the default apps (Bottles, Firefox, ...) on first boot
systemctl enable ultima-flatpak-setup.service
