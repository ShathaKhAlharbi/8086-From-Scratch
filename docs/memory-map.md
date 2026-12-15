# Proposed bootable ROM organization

**New design extension — not confirmed on the original breadboard.**

The 8086 has a 20-bit physical address space (1 MiB). Following reset, instruction fetch begins at physical `FFFF0h` (CS:IP = FFFFh:0000h). To support normal 16-bit instruction fetch, use two 8 KiB (8K × 8-bit) EEPROMs, with the 16 KiB logical region mapped at `FC000h–FFFFFh`.

![ROM organization](../images/diagrams/memory-map.svg)

| Bank | Data lines | Selection within ROM region | EEPROM address |
|---|---|---|---|
| Even | D0–D7 | A0 = 0 | CPU A1–A13 |
| Odd | D8–D15 | BHE# = 0 | CPU A1–A13 |

ROM selected when latched A19–A14 are all high and M/IO indicates memory. Additional logic qualifies each bank; this is not the original A13–A15 decoder arrangement. The 74LS138 can be part of the full decode, but additional gating is required. With `ROM` active-high and `BHE_n` active-low:

```
CE_even_n = not (ROM and not A0)
CE_odd_n  = not (ROM and not BHE_n)
OE_n      = RD_n
WE_n      = 1
```

Both banks select for an aligned word; an odd-address word requires two bus transfers. In the new extension, address `FC000h` maps to even bank offset 0, `FC001h` to odd bank offset 0, and `FFFF0h` maps to even bank offset `1FF8h`.

The reset vector contains a far jump to `FC00h:0000h` (physical `FC000h`). The firmware avoids stack operations because no RAM or interrupt vector table is included. This extension is a logical design and needs electrical implementation and verification before use.

See [bank wiring](../hardware/proposed-bank-connections.csv) and [ROM builder](../tools/build_rom.py).
