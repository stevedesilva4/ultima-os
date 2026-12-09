# Ultima OS on a Mac with an Apple chip (M1 to M5)

Apple-chip Macs can't replace macOS with Ultima: Linux only installs directly
on M1 and M2 (through the Asahi project). Instead, Ultima's **Mac edition**
runs in a window with UTM, a free app. It's built for Apple chips, so it runs
at close to full speed.

## 1. Get the files

1. Install UTM from <https://mac.getutm.app> (free) or the Mac App Store.
2. From the [latest release](https://github.com/stevedesilva4/ultima-os/releases/latest),
   download every file whose name ends in `-mac.qcow2.partNN`.
3. Open Terminal in your Downloads folder and join them:

   ```
   cat ultima-os-*-mac.qcow2.part* > ultima-mac.qcow2
   ```

## 2. Make the virtual machine

1. In UTM, click **+**, then **Virtualize**, then **Linux**.
2. Leave "Use Apple Virtualization" **off**. Skip the boot ISO (leave it empty) and click through to **Save**.
3. Memory: 8 GB if your Mac has 16 GB or more, otherwise 4 GB. CPU cores: 4.
4. Open the VM's settings, go to **Drives**, delete the empty drive, click
   **Import**, and choose `ultima-mac.qcow2`. Set its interface to **VirtIO**.
5. Under **Sharing**, choose **VirtFS** and pick a folder on your Mac to share
   (for example your home folder).
6. Start the VM. Log in with user `ultima`, password `ultima`, then change the password in Settings.

## 3. Reach your Mac's files

The shared folder appears in Ultima after you run this once in Terminal:

```
sudo mkdir -p /mnt/mac
echo 'share /mnt/mac 9p trans=virtio,version=9p2000.L,rw,_netdev,nofail 0 0' | sudo tee -a /etc/fstab
sudo mount -a
```

It's then in Files under `/mnt/mac`, and stays there after restarts.

## What's different from the PC edition

- The browser is Chromium (Google doesn't make Chrome for ARM Linux). It's the same engine, and you can sign in with your Google account.
- Steam and most Windows games don't run on ARM.
- Everything else works the same, including the assistant, the layouts and the liquid glass look.
