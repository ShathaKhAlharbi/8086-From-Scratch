# 8086 bus timing

In minimum mode, an ordinary bus transfer has T1–T4 states (and optional wait states). This is a conceptual explanation based on the processor architecture, not a timing measurement from the original lab.

![Conceptual bus cycle](../images/diagrams/bus-timing.svg)

| Phase | Function |
|---|---|
| T1 | Address and bank selection are valid; ALE opens the address latches. |
| T2 | Multiplexed lines change to data-bus function; direction and enable controls establish the data path. RD# or WR# asserts as appropriate. |
| T3 | Data transfer; READY can require wait states when a device is not fast enough. |
| Tw | Optional wait states extend the transfer. |
| T4 | Read/write and bus-enable controls return inactive. |

A0 and BHE# select which byte lanes participate. Upper address/status outputs and BHE#/S7 must be latched if their address-phase values are needed during later states. Clock, decoder, latch and transceiver propagation delays all affect read timing; do not assume a memory's access time alone guarantees operation. Refer to the exact CPU and EEPROM speed-grade timing tables.
