# EEPROM programming

## Original report workflow (p. 10)

1. Develop and test assembly in EMU8086.
2. Export BIN/HEX for external memory programming.
3. Select AT28C64B in MiniPro and load the binary or HEX file into the memory buffer.
4. Insert the device into the programmer (named Dataman 48Pro2 in the report) and invoke programming, including erase/write/verify as applicable.
5. Prepare the programmed chip for integration into the processor circuit.

| Buffer view | Programming dialog |
|---|---|
| ![Original buffer screenshot](../images/hardware/programming/eeprom-buffer.jpg) | ![Original programming screenshot](../images/hardware/programming/programmer-software.jpg) |

The report states programming was successful; no independent read-back file or original binary is available. The software/programmer pairing is transcribed as reported and has not been independently verified.

## New two-bank demo workflow

Generate the images with `python tools/build_rom.py --demo boot`. Load `build/boot_even.bin` into the lower-lane EEPROM and `build/boot_odd.bin` into the upper-lane EEPROM. Each file is exactly 8192 bytes. Use the correct programmer/device profile, orientation and supply. Read back each device and compare byte-for-byte with its corresponding file. Do not load the interleaved 16 KiB `boot_rom.bin` into a single 8 KiB device. Connect only to the proposed fully decoded bank circuit, then test under a verified clock/reset and timing setup. These steps are proposed, not completed historical work.
