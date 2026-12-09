# Ultima OS image
#
# Ultima is a Fedora Atomic (bootc) image: the whole operating system is
# defined in this file and rebuilt by CI on every push.

# Fedora release to build on. Bump it to move Ultima to a new Fedora.
ARG FEDORA_VERSION=44
# Base image. The NVIDIA edition swaps in Universal Blue's NVIDIA base, which
# ships the driver already signed and set up.
ARG BASE_IMAGE=ghcr.io/ublue-os/kinoite-main

# Build context: scripts and files that are copied in, without being shipped
FROM scratch AS ctx
COPY build_files /
COPY system_files /system_files

# Base: Fedora Kinoite (KDE Plasma) from Universal Blue, with media codecs
# and bootc support.
FROM ${BASE_IMAGE}:${FEDORA_VERSION}

RUN --mount=type=bind,from=ctx,source=/,target=/ctx \
    --mount=type=cache,dst=/var/cache \
    --mount=type=cache,dst=/var/log \
    --mount=type=tmpfs,dst=/tmp \
    /ctx/build.sh

# Fail the build if the result is not a valid bootable container
RUN bootc container lint
