import unittest
from tools.build_rom import build, locate, selected_banks, PROGRAMS, RESET_JUMP


class RomTests(unittest.TestCase):
    def test_sizes(self):
        for demo in PROGRAMS:
            self.assertEqual(tuple(map(len, build(demo))), (16384, 8192, 8192))

    def test_interleave_roundtrip(self):
        for demo in PROGRAMS:
            rom, even, odd = build(demo)
            merged = bytearray(len(rom))
            merged[::2], merged[1::2] = even, odd
            self.assertEqual(merged, rom)

    def test_reset_vector(self):
        rom, even, odd = build('boot')
        self.assertEqual(rom[0x3ff0:0x3ff5], RESET_JUMP)
        self.assertEqual(even[0x1ff8], 0xea)
        segment = int.from_bytes(rom[0x3ff3:0x3ff5], 'little')
        offset = int.from_bytes(rom[0x3ff1:0x3ff3], 'little')
        self.assertEqual(segment * 16 + offset, 0xfc000)

    def test_address_boundaries(self):
        self.assertEqual(locate(0xfc000), ('even', 0))
        self.assertEqual(locate(0xfc001), ('odd', 0))
        self.assertEqual(locate(0xffff0), ('even', 0x1ff8))
        self.assertEqual(locate(0xfffff), ('odd', 0x1fff))
        for a in (0xfbfff, 0x100000):
            with self.assertRaises(ValueError): locate(a)

    def test_bank_selection(self):
        self.assertEqual(selected_banks(0, 0), ('even', 'odd'))
        self.assertEqual(selected_banks(0, 1), ('even',))
        self.assertEqual(selected_banks(1, 0), ('odd',))
        self.assertEqual(selected_banks(1, 1), ())

    def test_program_bytes(self):
        self.assertEqual(build('boot')[0][:4], bytes.fromhex('FA FC EB FE'))
        self.assertEqual(build('display')[0][:16], bytes.fromhex('FA FC BA 86 00 B0 80 EE BA 80 00 B0 3F EE EB FE'))
