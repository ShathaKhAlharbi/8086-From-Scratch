# Validation and evidence

## Original observations

![Signal probing](../images/hardware/testing/signal-probing.jpg)

![Oscilloscope screen](../images/hardware/testing/oscilloscope.jpg)

Page 9 documents using a Tektronix TDS 2024C oscilloscope to observe CLK, ALE and RESET, and discusses READY and interrupts. The scope photograph establishes signal activity; channel assignments, precise timing values and raw captures are not available. The report describes the system as operating correctly, but the surviving evidence does not establish verified execution from external EEPROM.

| Item | Evidence |
|---|---|
| CPU and logic IC assembly | Original photos (pp. 5–6) |
| Clock/reset hookup | Original photo and description (p. 8) |
| Bus/control signal observation | Original scope photo and narrative (p. 9) |
| EEPROM programming | Original software screenshots and narrative (p. 10) |
| Full address decoding and bank selection | Not verified as built |
| Actual original firmware | Not available |
| Seven-segment interface | Schematic only (p. 12) |
| New ROM-builder checks | Reproducible Python tests; no CPU simulation or hardware test |

## Proposed bring-up checklist

- Verify 5 V rail, ground continuity, decoupling, device pinouts and no shorts before connecting the CPU.
- Verify clock frequency/duty and reset pulse against the actual CPU datasheet.
- Observe ALE with latched address outputs; confirm stability after T1.
- Trigger on memory reads after reset and inspect `FFFF0h` address and both data lanes.
- Verify decoder chip selects, read strobes and transceiver direction; check for bus contention.
- Read back both programmed EEPROMs and compare against generated files.
- Observe fetches at the reset vector and far-jump destination. For the new display extension, verify I/O writes at `0086h` and `0080h` before connecting the display.

All proposed checks require actual hardware; none are represented as measurements already taken.
