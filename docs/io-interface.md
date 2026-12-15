# Optional 8255A seven-segment interface

The report's bonus schematic (p. 12) shows an 8255A with an address latch and a seven-segment display driven by Port A. It describes a latched display value controlled by the processor; physical implementation and display operation are not documented.

![Proposed I/O mapping](../images/diagrams/io-interface.svg)

For a new lower-byte-lane interface, connect D0–D7 to the 8255A data bus, CPU latched A1/A2 to the PPI A0/A1 inputs, and qualify CS# with I/O cycle, even byte lane and full port-address decode. Connect RD#/WR# and a valid reset. A proposed map is:

| CPU I/O port | 8255A register |
|---|---|
| 0080h | Port A |
| 0082h | Port B |
| 0084h | Port C |
| 0086h | Control |

The illustrative display firmware writes `80h` to the control register (mode 0, all ports output) and `3Fh` to Port A to show zero on an active-high common-cathode display with bits PA0–PA6 mapped to segments a–g. PA7 is decimal point/off. Use suitable segment resistors and drivers compatible with the actual 8255A output-current limits; do not directly drive a display without a current-budget check. Common-anode displays require different polarity. This mapping and code are new, not the original bonus schematic's verified port addresses.
