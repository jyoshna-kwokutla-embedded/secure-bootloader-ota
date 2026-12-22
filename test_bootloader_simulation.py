"""Unit tests for the secure bootloader simulation.

Run: python3 -m unittest test_bootloader_simulation -v
"""

import unittest

import bootloader_simulation as bootloader


class BootloaderSimulationTests(unittest.TestCase):
    def test_valid_image_boots_slot_b(self) -> None:
        image = b"firmware v2 - new feature"
        result = bootloader.boot_decision(image, bootloader.image_hash(image))
        self.assertIn("Booting Slot B", result)

    def test_corrupted_image_rolls_back_to_slot_a(self) -> None:
        expected = bootloader.image_hash(b"firmware v2 - new feature")
        result = bootloader.boot_decision(b"firmware v2 - corrupted", expected)
        self.assertIn("Rolling back to Slot A", result)

    def test_single_byte_change_changes_hash(self) -> None:
        self.assertNotEqual(
            bootloader.image_hash(b"firmware v2"),
            bootloader.image_hash(b"firmware v3"),
        )

    def test_hash_is_stable_for_same_image(self) -> None:
        image = b"firmware v1 - known good"
        self.assertEqual(bootloader.image_hash(image), bootloader.image_hash(image))


if __name__ == "__main__":
    unittest.main()
