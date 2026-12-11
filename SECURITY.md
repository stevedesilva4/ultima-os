# Security policy

## Reporting a problem

Please report security problems privately with GitHub's **Report a vulnerability** button on the [Security tab](https://github.com/stevedesilva4/ultima-os/security/advisories/new), not in a public issue. We aim to reply within 3 days and to ship a fix in the next image build.

## How Ultima OS stays safe

- **Atomic, image-based updates.** The whole OS is one signed image. An update either applies completely or not at all, and the previous version stays in the boot menu, so a bad update can be undone at the next start.
- **Fast fixes.** Images rebuild on every change and every Monday, picking up Fedora's security updates. Installed PCs check for a new image every day and get it ready in the background; it starts at the next restart.
- **Signed images.** Every image is signed with Sigstore in GitHub Actions; see [docs/secure-boot.md](docs/secure-boot.md) to verify one.
- **Secure Boot** works on the standard edition and, after a one-time key enrolment, on the NVIDIA edition.
- **Sandboxed apps.** Apps from Flathub, Windows apps (one Wine bottle each), Android apps (Waydroid) and other Linux apps (Distrobox) run separately from the system.
- **Firewall on** by default (firewalld). Settings › Firewall shows and changes what is allowed in.
- **The assistant asks first** before installing software, deleting or moving files.

## Supported versions

Only the latest image of each edition (`ultima-os`, `ultima-os-nvidia`, `ultima-os-arm`) gets fixes. Run `sudo bootc upgrade` to update now.
