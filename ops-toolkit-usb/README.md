# ops-toolkit-usb

Source: [d-rich-cloud/ops-toolkit-usb](https://github.com/d-rich-cloud/ops-toolkit-usb)

## Overview
This repository documents the creation and organization of a dedicated "Ops Toolkit" USB drive. This drive serves as a portable field kit for system recovery, OS provisioning, and offline technical reference.

## Hardware & Software
- **Media:** 32GB USB 3.0 Flash Drive
- **Method:** Dedicated Bootable Installer (No multi-boot overhead)
- **OS Image:** Ubuntu 24.04.3 LTS (Noble Numbat)

## Why This Matters (Security/Ops Perspective)
- **Air-Gapped Reference:** Provides critical manuals and tools when network access is unavailable.
- **Integrity:** Using a dedicated installer ensures a clean, predictable baseline for every rebuild.
- **Efficiency:** Reduces "Time to Restore" (TTR) for failed hardware.

## Drive Structure

`/isos/`, `/manuals/`, and `/scripts/` live on the USB stick. They are kept offline and are not files in this repository. Do not commit disk images, manuals, or local scripts here.

- `/isos/` — OS images, copied onto the stick only after the check below.
- `/manuals/` — PDF documentation for Ubiquiti, DW Spectrum, and AWS Security.
- `/scripts/` — Baseline configuration scripts for new Linux installs.

## ISO checksum and signature verification

This repository does not ship an image or a checksum. Check the file you put on the stick against Ubuntu's signed list. A matching hash shows the bytes match that list. The signature shows Ubuntu signed the list.

The commands below follow [Ubuntu's image integrity verification](https://documentation.ubuntu.com/security/software-integrity/image-verification/) for the Noble (24.04) series, which is the series these notes use. Run them in the directory that contains the ISO. Install `gpgv` and `curl` if either command is missing.

```bash
curl -fsSL -o ubuntu.gpg "https://archive.ubuntu.com/ubuntu/project/ubuntu-archive-keyring.gpg"
curl -fsSL -o SHA256SUMS "https://releases.ubuntu.com/noble/SHA256SUMS"
curl -fsSL -o SHA256SUMS.gpg "https://releases.ubuntu.com/noble/SHA256SUMS.gpg"

gpgv --keyring ./ubuntu.gpg ./SHA256SUMS.gpg ./SHA256SUMS
sha256sum -c --ignore-missing ./SHA256SUMS
```

- `gpgv` must report a good signature from "Ubuntu CD Image Automatic Signing Key (2012)", UID `cdimage@ubuntu.com`. If it does not, stop and do not flash the file.
- `sha256sum` must print `OK` on the line for the ISO you are flashing. These notes used the 24.04.3 image, so the line you care about is the one whose name matches that file (desktop or live-server). A checksum for 24.04.3 does not apply to a later point release, and a later file in the same list is a different image.
- If `sha256sum` says no file was verified, the ISO is not in this directory, or its filename is not in `SHA256SUMS`.
- Trust this signed list, not a hash pasted into a README. This page deliberately does not copy one.

## Lessons Learned
- **Flashing vs. Copying:** Confirmed that flashing an ISO creates a bootable partition table, overwriting existing data.
- **UEFI Compatibility:** Verified that modern HP hardware requires GPT/UEFI formatting for the installer to be recognized.
