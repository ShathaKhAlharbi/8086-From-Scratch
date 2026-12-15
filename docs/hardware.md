# Hardware integration

## Archived design

The project report (pp. 3–8) describes a discrete Intel 8086 system on breadboards with a regulated 5 V rail, address latches, data transceivers, decoder and external EEPROM. Photos show the initial CPU installation, final labeled assembly, and lab-trainer probing.

![Initial CPU assembly](../images/hardware/assembly/cpu-assembly.jpg)

| Signal | Reported setup / design intent |
|---|---|
| VCC/GND | Regulated +5 V and common ground |
| INTR, NMI | Held low during normal testing |
| TEST | Held low, allowing WAIT to complete |
| READY | Held high; no wait states requested |
| CLK | External function generator |
| RESET | External TTL-mode generator |
| ALE | Controls address latches |

The report depicts minimum-mode signals. For a new build, strap MN/MX# high for minimum mode; verify clock levels, duty cycle and frequency for the actual 8086 speed grade. A standard 8284A clock/reset circuit or equivalent verified circuitry is preferable to assuming a generic square wave meets specifications. RESET must be asserted for the required duration and deasserted correctly; observe power-up requirements in the device datasheet. READY high is valid only after the memory and logic timing budget is checked. Decouple each IC locally and keep wiring short.

## Address demultiplexing

Two octal latches capture AD0–AD15 during T1 while ALE is high; after ALE falls, they retain A0–A15 while AD lines carry data. For a fully decoded 20-bit system, a third latch captures A16–A19 and BHE# during T1. The report's page 11 diagram includes this upper latch; its actual installation is not verified.

## Data and control

Two 74LS245 devices can buffer D0–D7 and D8–D15. For a proposed minimum-mode circuit, with CPU connected to A and peripheral bus to B, use DT/R for DIR and DEN# for OE#. The 74LS244 is a unidirectional control buffer for M/IO, RD# and WR# if required. The report has conflicting buffer part labels and enable descriptions on pp. 7 and 11; this is the recommended design interpretation, not a recovered pinout. Confirm output-enable polarity and direction before energizing hardware.

## Decoder and memory

The original notes describe a 74LS138 using A13–A15 as its three select inputs, and an AT28C64B. A decoder fed only those bits will alias selections over the upper address bits unless qualified elsewhere. The 8086 selects even/odd byte banks using A0 and BHE#. A single 8-bit EEPROM on the lower lane cannot provide general instruction fetch across both lanes. The report does not document how this was resolved. See [the proposed memory design](memory-map.md) for a complete logical alternative.

![Final labeled breadboard](../images/hardware/assembly/assembled-system.jpg)
