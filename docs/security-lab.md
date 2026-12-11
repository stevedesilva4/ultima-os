# Security Lab

**Only test computers, networks and websites that you own or have written permission to test.** In Kenya, unauthorised access is a crime under the Computer Misuse and Cybercrimes Act, 2018, and most countries have similar laws.

## Installed with Ultima OS

| Area | Tools |
| --- | --- |
| Network | Nmap, Ncat, Wireshark, tcpdump, Masscan, Ettercap, hping3, socat, mtr, WireGuard, OpenVPN |
| Websites | OWASP ZAP (Flathub), whois, dig. sqlmap and Nikto aren't in Fedora, so they come with the Kali toolbox (*Top 10* includes sqlmap; *Web apps* includes Nikto). |
| Passwords | John the Ripper, hashcat, Hydra |
| Wi-Fi | Aircrack-ng, iw (needs an adapter with monitor mode) |
| Reverse engineering | Ghidra (Flathub), Rizin, binwalk, GDB, strace, ltrace |
| Forensics and defence | Sleuth Kit, TestDisk, ClamAV, Lynis, firewalld |

The build log lists any tool Fedora no longer ships, and Security Lab shows "Get it in Kali" for it.

## Kali toolbox

Security Lab › Kali toolbox creates a Kali Linux container with Distrobox. It shares your home folder and screen, so Kali tools feel built in, but it doesn't change Ultima OS. Choose *Top 10* (about 1 GB), *Web apps*, *Wireless* or *Everything* (about 8 GB). Open it from Security Lab, or run `distrobox enter ultima-kali`.

## Packet capture

Wireshark needs permission to capture. Security Lab › Network › *Allow packet capture for me* adds you to the `wireshark` group; sign out and back in afterwards.

## Practise legally

[TryHackMe](https://tryhackme.com), [Hack The Box](https://www.hackthebox.com), [PortSwigger Web Security Academy](https://portswigger.net/web-security) and [OverTheWire](https://overthewire.org).
