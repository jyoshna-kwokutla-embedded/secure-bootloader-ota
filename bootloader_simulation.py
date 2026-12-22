"""Secure bootloader simulation: A/B OTA with hash verification and rollback.

Models the boot decision on a PC before porting to STM32/ESP32 hardware:

- Slot A holds the currently running, known-good firmware.
- Slot B receives the new firmware image over the air.
- The bootloader verifies Slot B's SHA-256 hash before starting it.
- On mismatch, it stays on Slot A (rollback).

Run: python3 bootloader_simulation.py
"""

import hashlib


def image_hash(data: bytes) -> str:
    """Return a short SHA-256 fingerprint of a firmware image."""
    return hashlib.sha256(data).hexdigest()[:12]


def boot_decision(slot_b_image: bytes, expected_hash: str) -> str:
    """Verify Slot B and return which slot the bootloader should start."""
    actual_hash = image_hash(slot_b_image)
    print(f"Slot B hash: {actual_hash} (expected: {expected_hash})")
    if actual_hash == expected_hash:
        return "Verification passed. Booting Slot B (new firmware)."
    return "Verification failed. Rolling back to Slot A (known-good firmware)."


def main() -> None:
    slot_a = b"firmware v1 - known good"
    slot_b_valid = b"firmware v2 - new feature"
    slot_b_corrupted = b"firmware v2 - corrupted during download"

    # Expected hash supplied with the signed update package.
    expected = image_hash(slot_b_valid)

    print(f"Slot A (running): {slot_a.decode()}")
    print("\nCase 1: valid update")
    print(boot_decision(slot_b_valid, expected))
    print("\nCase 2: corrupted update")
    print(boot_decision(slot_b_corrupted, expected))

    print("\nSimulation complete.")


if __name__ == "__main__":
    main()
