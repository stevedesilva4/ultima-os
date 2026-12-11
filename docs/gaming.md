# Gaming on Ultima OS

Open **Game Center** from the taskbar. It has every store, emulator and setting in one place.

## Stores

| Store | App | Notes |
| --- | --- | --- |
| Steam | Steam | Turn on *Steam Play for all other titles* in Steam › Settings › Compatibility once. |
| Epic Games, GOG, Amazon Prime Gaming | Heroic | Sign in to each store inside Heroic. |
| Battle.net, EA app, Ubisoft Connect, Rockstar | Lutris | Search the store's name in Lutris and press Install. |
| Anything else for Windows | Bottles | Double-click the game's `.exe`. |
| Minecraft: Java Edition | Prism Launcher | Sign in with your Microsoft account. |

ProtonUp-Qt adds newer Proton builds (GE-Proton) that fix many games, and Protontricks adds missing Windows parts to one Steam game.

## Retro and consoles

RetroArch (NES, SNES, Mega Drive, Game Boy, PlayStation and more), PCSX2 (PS2), RPCS3 (PS3), PPSSPP (PSP), Dolphin (GameCube, Wii), Cemu (Wii U) and melonDS (DS). Bring your own game files, dumped from discs and cartridges you own. Some emulators also need a BIOS file from your own console.

## What won't run

Some online games use kernel-level anti-cheat that only allows Windows, so they don't run on any Linux system. At the time of writing that includes Valorant, Fortnite, recent Call of Duty, Rainbow Six Siege, PUBG, League of Legends and Battlefield. Check any game at [areweanticheatyet.com](https://areweanticheatyet.com) or [ProtonDB](https://www.protondb.com). Xbox Cloud Gaming and GeForce NOW run many of them in Chrome.

## Speed

- **Game Mode** (Feral GameMode) raises priority while a game runs. In Steam, set a game's launch options to `gamemoderun %command%`.
- **Performance overlay** (MangoHud): turn it on for every game in Game Center › Performance. Right Shift + F12 hides it.
- **Gaming space**: Do Not Disturb, performance power and a dark wallpaper, from Spaces or Game Center.
- **NVIDIA**: use the `ultima-os-nvidia` image for full speed (see [secure-boot.md](secure-boot.md)).
- **Older PCs**: Ultima turns on light mode automatically on Intel 4th to 7th gen or less than 6 GB of memory.

## Controllers

Xbox (USB and Bluetooth), PlayStation 4 and 5, Switch Pro and Joy-Con, 8BitDo and most generic pads work out of the box. The Xbox Wireless Adapter USB dongle needs the xone driver, which isn't included yet.
