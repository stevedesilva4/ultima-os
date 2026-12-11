# Secure Boot on Ultima OS

Secure Boot makes the PC start only boot software with a trusted signature. Ultima OS supports it.

## Standard edition (`ultima-os`) and Mac edition

Nothing to do. Ultima uses Fedora's signed boot loader (shim) and signed kernel, so it boots with Secure Boot turned on, just like Windows.

## NVIDIA edition (`ultima-os-nvidia`)

The NVIDIA driver is built by Universal Blue and signed with their key. Your PC doesn't know that key yet, so enrol it once:

1. Open a terminal and run:

   ```
   sudo mokutil --import /etc/pki/akmods/certs/akmods-ublue.der
   ```

   When it asks for a password, type `universalblue` (twice). This one-time password only confirms the next step.
2. Restart. A blue **MOK management** screen appears. Choose **Enroll MOK**, then **Continue**, **Yes**, type `universalblue`, and **Reboot**.
3. Check it worked: `mokutil --sb-state` says `SecureBoot enabled`, and *Game Center › Performance* shows the NVIDIA driver loaded.

If you skip this, the PC still starts, but the NVIDIA driver can't load while Secure Boot is on. You can also turn Secure Boot off in the firmware settings (see [hardware.md](hardware.md) for each brand's key).

## Check the image you run is genuine

Every image is signed in GitHub Actions with Sigstore keyless signing. To check one yourself on any computer with [cosign](https://docs.sigstore.dev/cosign/system_config/installation/):

```
cosign verify ghcr.io/stevedesilva4/ultima-os:latest \
  --certificate-identity-regexp 'https://github.com/stevedesilva4/ultima-os/.github/workflows/build.yml@.*' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com
```

Sources: [Universal Blue, Secure Boot](https://universal-blue.discourse.group/t/secure-boot-notice/405), [Bazzite docs, Secure Boot](https://docs.bazzite.gg/General/Installation_Guide/secure_boot/).
