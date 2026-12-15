"""Generate explicit 8086 machine-code images for the proposed two-bank extension."""
import argparse
from pathlib import Path

ROM_BASE = 0xFC000
ROM_SIZE = 0x4000
RESET = 0xFFFF0
BANK_SIZE = ROM_SIZE // 2
PROGRAMS = {
    'boot': bytes.fromhex('FA FC EB FE'),
    'display': bytes.fromhex('FA FC BA 86 00 B0 80 EE BA 80 00 B0 3F EE EB FE'),
}
RESET_JUMP = bytes.fromhex('EA 00 00 00 FC')


def locate(address):
    """Return byte lane and EEPROM address for a physical ROM byte."""
    if not ROM_BASE <= address < ROM_BASE + ROM_SIZE:
        raise ValueError('Address outside proposed ROM window')
    offset = address - ROM_BASE
    return ('odd' if offset & 1 else 'even', offset >> 1)


def selected_banks(a0, bhe_n):
    """Return enabled byte lanes for latched A0 and active-low BHE."""
    if a0 not in (0, 1) or bhe_n not in (0, 1):
        raise ValueError('Expected binary signal levels')
    return tuple(b for b, enabled in (('even', not a0), ('odd', not bhe_n)) if enabled)


def build(demo):
    rom = bytearray([0xff]) * ROM_SIZE
    program = PROGRAMS[demo]
    rom[:len(program)] = program
    offset = RESET - ROM_BASE
    rom[offset:offset + len(RESET_JUMP)] = RESET_JUMP
    return bytes(rom), bytes(rom[0::2]), bytes(rom[1::2])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--demo', choices=PROGRAMS, default='boot')
    parser.add_argument('--out', type=Path, default=Path('build'))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    for suffix, data in zip(('rom', 'even', 'odd'), build(args.demo)):
        path = args.out / f'{args.demo}_{suffix}.bin'
        path.write_bytes(data)
        print(f'{path}: {len(data)} bytes')


if __name__ == '__main__':
    main()
