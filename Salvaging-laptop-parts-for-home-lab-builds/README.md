# Salvaged Laptop Parts → Home Lab Builds

Source: [d-rich-cloud/Salvaging-laptop-parts-for-home-lab-builds](https://github.com/d-rich-cloud/Salvaging-laptop-parts-for-home-lab-builds)

Salvaging useful parts from a Razer Blade laptop with a damaged GPU, battery, and power input. Written while changing careers into IT.

This repo documents how I salvaged usable parts from a dead laptop (display, fans, speakers, Wi-Fi board, SSD) and how I repurpose them into practical home lab projects while building IT skills.

## Why this exists
I’m transitioning into IT and wanted hands-on projects that:
- cost very little,
- produce something useful,
- teach troubleshooting, hardware basics, Linux/Windows fundamentals, and documentation.

## Salvaged Parts Inventory
From the dead machine, I successfully salvaged:

- **Display assembly** (complete lid/screen)
- **Fans**
- **Speakers**
- **Wi-Fi board**
- **M.2 SSD**

> Note: On some laptops (including many thin gaming models), RAM is soldered to the board and not realistically salvageable without microsoldering.

## What you can build with these parts

### 1) SSD → External drive + backups + boot media
**Use cases**
- External storage for backups (3-2-1 backup practice)
- Portable OS installer/boot drive
- Scratch disk for VMs or ISOs

**What you need**
- M.2 NVMe (or SATA) USB enclosure (match your SSD type)
- Another computer to initialize/format

**Skills you practice**
- Disk identification, partitioning, formatting
- SMART health checks
- Backup workflows (rsync/robocopy), encryption (BitLocker/LUKS)

**Ideas**
- Create a “Lab Tools” drive: ISOs, drivers, scripts, documentation.
- Set up encrypted backup: weekly laptop → external SSD.

### 2) Wi-Fi board → Wireless troubleshooting lab
**Use cases**
- Replace a faulty Wi-Fi card in another compatible laptop
- Learn antenna routing + RF basics (basic level)
- Driver/firmware troubleshooting in Linux/Windows

**What you need**
- A compatible system (many use M.2 Key E, but not all are interchangeable)
- Proper antennas (Main/Aux)

**Skills you practice**
- Hardware compatibility checks
- Device Manager / `lspci` / `lsmod` troubleshooting
- Driver installation, firmware packages, logs

### 3) Fans → Cooling experiments / “airflow bench”
**Use cases**
- Spares for same model repairs
- DIY cooling for a mini lab enclosure (low-power gear)
- Learn fan control basics (voltage/PWM)

**What you need**
- 5V/12V supply as required (check fan label/spec)
- Optional: PWM controller or a simple DC fan controller
- Basic wiring tools

**Skills you practice**
- Power requirements and safe wiring
- Airflow planning, noise vs cooling tradeoffs

### 4) Speakers → Audio + alerts for lab gear
**Use cases**
- Add basic speakers to a bench PC
- Build an “alert box” (audio beep/voice alert for monitoring)

**What you need**
- Small amplifier board (laptop speakers are typically not line-level)
- Power supply for amp
- 3.5mm/Bluetooth audio input (depending on amp)

**Skills you practice**
- Reading component specs
- Basic electronics + integration testing

### 5) Display assembly → Parts resale or dedicated bench display
**Use cases**
- Sell as replacement part (often highest value)
- If you have the right controller board: turn into an external monitor (advanced)

**What you need**
- Panel model number (from the panel sticker)
- A compatible LCD controller board (varies by panel)

**Skills you practice**
- Identifying hardware by part numbers
- Researching compatibility
- Safe handling of fragile components

> Turning laptop panels into monitors is possible but can be time-consuming. Treat it as an “advanced” project unless you enjoy hardware research.

## Data safety checklist (before selling/reusing parts)
- If the **SSD** contained personal data:
  - Verify the drive is yours and backed up if needed.
  - Secure erase when possible (tool depends on NVMe/SATA).
  - If secure erase isn’t available, use full-disk encryption + format, or overwrite methods appropriate for SSDs (note: overwriting is not always equivalent to secure erase on SSDs).

## Documentation habits (what I’m practicing)
For each project, I keep:
- Goal and acceptance criteria (what “done” looks like)
- Parts list + costs
- Steps taken (commands, screenshots)
- Problems encountered + how I fixed them
- What I’d do differently next time

## Project Ideas Roadmap
- [ ] SSD: set up encrypted backups + a weekly backup script
- [ ] SSD: create a bootable “IT toolkit” drive (ISOs + diagnostics)
- [ ] Wi-Fi: driver troubleshooting notes (Windows + Linux)
- [ ] Fans: build a simple fan test rig (safe power + control)
- [ ] Speakers: add amp + create a monitoring alert box
- [ ] Display: identify panel model + research controller boards (optional)

## Notes on my specific salvage
I pulled: display, fans, speakers, Wi-Fi board, SSD.

### Featured Salvage: Samsung PM961 512GB NVMe SSD
- **Model**: MZ-VLW5120 (PM961)
- **Interface**: PCIe Gen3 x4 / NVMe
- **Form Factor**: M.2 2280
- **Project**: This will be my primary "Live Boot" drive for testing different Linux distributions (Ubuntu, Proxmox, TrueNAS) without modifying my main workstation's storage.

## License
MIT. Copyright David W. Rich. See the repository [LICENSE](../LICENSE).
