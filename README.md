# Intel 8086 Breadboard Microprocessor System

![Architecture](https://img.shields.io/badge/Architecture-Intel%208086-334155) ![Hardware](https://img.shields.io/badge/Hardware-Breadboard-0F766E) ![Firmware](https://img.shields.io/badge/Firmware-x86%20Assembly-475569)

A discrete-logic implementation of an Intel 8086 microprocessor system, built on solderless breadboards to explore multiplexed buses, memory interfacing, control signals and external EEPROM programming.

<p align="center"><img src="images/hardware/assembled-system.jpg" width="420" alt="Original assembled 8086 hardware with labeled ICs"></p>
<p align="center"><em>Original team prototype — recovered from the project report, page 6 (reduced-resolution preview).</em></p>

## Project overview

- Demultiplexed AD0–AD15 using 74LS373 transparent latches and the ALE signal.
- Interfaced bidirectional data buses with 74LS245 transceivers and documented control buffering and chip-select decoding.
- Configured power, clock and reset on a physical lab trainer; observed digital activity with an oscilloscope.
- Developed assembly in EMU8086 and documented EEPROM programming with MiniPro and a Dataman 48Pro2 (as named in the report).
- Explored an 8255A programmable peripheral interface driving a seven-segment display as a bonus schematic.

## System architecture

![8086 system block diagram](images/diagrams/architecture.svg)

The diagram summarizes the reported design intent; it is not a pin-verified as-built netlist. The original report names an 8 KiB (8K × 8-bit) EEPROM, but does not establish both 8086 memory banks or complete 20-bit address decoding. A proposed two-bank bootable extension is documented separately below.

## Hardware

| Component | Role |
|---|---|
| Intel 8086 | 16-bit processor, multiplexed address/data bus |
| 74LS373 | Address demultiplexing |
| 74LS245 | Bidirectional data transfer |
| 74LS244 | Control-signal buffering (described in the report) |
| 74LS138 | Active-low chip-select decoding |
| AT28C64B | 8 KiB parallel EEPROM |
| Function generator | External clock and reset stimulus |
| Tektronix TDS 2024C | Oscilloscope shown in the report |
| 8255A | Optional I/O extension, schematic only |

See the [bill of materials](hardware/bom.csv) and [hardware design notes](docs/hardware.md) for evidence status and wiring considerations.

## Physical implementation and validation

| Initial processor setup | Control-signal setup |
|---|---|
| <img src="images/hardware/cpu-assembly.jpg" width="200" alt="8086 on breadboard"> | <img src="images/hardware/clock-reset-setup.jpg" width="200" alt="Lab trainer and probes"> |
| **Oscilloscope observation** | **EEPROM programming** |
| <img src="images/hardware/oscilloscope.jpg" width="200" alt="Original oscilloscope waveforms"> | <img src="images/hardware/programmer-software.jpg" width="200" alt="Original EEPROM software"> |

The report documents clock, ALE and RESET observation, and an EEPROM erase/write/verify workflow. No raw traces, clock frequency, ROM dump, original assembly source, or verified end-to-end instruction execution log were preserved. The photographs establish the physical work; they do not independently establish a successful ROM boot. See [validation notes](docs/validation.md).

## Firmware and reproducible extension

The original project used EMU8086. The original source is unavailable, so this repository includes **new illustrative firmware**, not recovered course code. The proposed memory map places two 8 KiB EEPROMs in the top 16 KiB of the 1 MiB address space, covering the reset vector at `0xFFFF0`. A minimal stack-free loop and an optional 8255A display example are supplied.

![Proposed ROM organization](images/diagrams/memory-map.svg)

```bash
python tools/build_rom.py --demo boot
python tools/build_rom.py --demo display
python -m unittest discover -s tests -v
```

Each build emits a 16 KiB logical ROM and separate 8 KiB even/odd bank images in `build/`. The Python tool uses explicit 8086 instruction encodings; NASM-style equivalents are included for readability. These images target the proposed extension only, not the unverified original wiring. Tests check address mapping, reset-vector placement and bank interleaving; they do not emulate a CPU.

## Repository guide

| Path | Contents |
|---|---|
| [`docs/`](docs/) | Design notes, bus timing, EEPROM programming, I/O interface, validation, references |
| [`hardware/`](hardware/) | BOM and proposed memory-bank connections |
| [`firmware/`](firmware/) | New assembly examples |
| [`tools/`](tools/) | Python ROM image builder and address decoder |
| [`tests/`](tests/) | ROM and memory-map unit tests |
| [`images/`](images/) | Original project photographs and new explanatory diagrams |

## Skills demonstrated

Microprocessor architecture · Digital logic · Breadboard prototyping · Bus interfacing · EEPROM programming · Assembly language · Oscilloscope-based debugging · Technical documentation

## Credits and scope

Originally completed as a team microprocessor systems project. Original project photos are cropped from the team report and published as reduced-resolution previews. The repository is a retrospective documentation and engineering extension, not a claim that every proposed circuit or demo was implemented during the original project. No institutional or student identifiers are redistributed.
