# Secure Bootloader and OTA Firmware Update Framework

[![tests](https://github.com/jyoshna-kwokutla-embedded/yocto-embedded-linux-gateway/actions/workflows/tests.yml/badge.svg)](https://github.com/jyoshna-kwokutla-embedded/yocto-embedded-linux-gateway/actions/workflows/tests.yml)


Secure firmware update framework with A/B slot management and SHA-256 image integrity verification before first boot. A failed verification triggers automatic rollback to the known-good firmware, so an interrupted or corrupted update cannot brick the device.

## Hardware and Tools

- Target MCU: STM32 / ESP32
- Bootloader: custom secure bootloader, A/B flash partitions
- Security: SHA-256 hash verification, digital signature verification (roadmap)
- Interfaces: SPI, I2C, UART, OTA download
- Languages: Embedded C/C++ (firmware), Python (PC simulation and tests)
- Debug: JTAG

## Architecture

```mermaid
flowchart LR
    U["OTA update package"] --> B["Slot B<br/>new firmware"]
    B --> V{"SHA-256<br/>verification"}
    V -->|pass| NB["Boot Slot B"]
    V -->|fail| RA["Rollback to Slot A<br/>known-good firmware"]
```

Board photo and wiring diagram will be added with the STM32/ESP32 hardware port.

## Demo

PC simulation output:

```text
Slot A (running): firmware v1 - known good

Case 1: valid update
Slot B hash: 3d00329fb056 (expected: 3d00329fb056)
Verification passed. Booting Slot B (new firmware).

Case 2: corrupted update
Slot B hash: 5fa71e2216bb (expected: 3d00329fb056)
Verification failed. Rolling back to Slot A (known-good firmware).
```

## Result

Valid image boots from Slot B; corrupted image is rejected and the device rolls back to Slot A. 4 unit tests passing (valid boot, rollback, hash sensitivity, hash stability).

## Build and Run

```bash
python3 bootloader_simulation.py
python3 -m unittest test_bootloader_simulation -v
```

## Status

Started December 2026. Status: in development — PC simulation complete, STM32/ESP32 flash partition port next, followed by signature verification and OTA download with interrupted-update recovery.

## Hardware Design

Custom 2-layer PCB designed in Altium Designer with ESP32-WROOM-32E, W25Q128 SPI flash, USB-C 5V input with AMS1117-3.3 regulator, UART header, EN/BOOT buttons and status LED. Schematic, PCB layout, 3D board render (render, not a photograph) and BOM are in the `Hardware Project -2/` folder. Status: board designed and routed, fabrication and bring-up pending.
