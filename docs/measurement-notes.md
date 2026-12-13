# Measurement provenance and limitations

The original project was completed in May 2026 for a VLSI design course. Figures are extracted from the supplied report (pages 2–8). The original inverter schematic (`Draft1.asc`) was subsequently supplied and is preserved byte-for-byte as `circuits/inverter_original.asc`. It confirms 2.5 V supply, a 2:1 PMOS/NMOS width ratio, four-terminal MOSFET symbols, and `.tran 0 50n 0 100p`. It contains no explicit model cards, output load, or measurement directives. The original compound-gate schematic (`Draft3.asc`) is now also preserved byte-for-byte as `circuits/compound_gate_original.asc`. It contains 16 MOSFET symbols, a 2.5 V supply, six pulse sources (periods 20–640 ns, rise/fall times 100 ps), and `.tran 0 1280n 0 100p`. No explicit per-device W/L parameters, model cards, load capacitors or measurement directives appear in that file. Original `.raw` files, explicit model cards and logs were not provided.

| Quantity | Inverter | Compound gate |
|---|---:|---:|
| Supply | 2.5 V | 2.5 V |
| Reported tPLH | 2.2 ps | 11.93 ps |
| Reported tPHL | 14.66 ps | 3.71 ps (absolute cursor difference) |
| Reported mean delay | 8.45 ps | 7.82 ps (not validated) |
| Transistor count | 2 | 16 |

The compound-gate falling-edge screenshot (report p.7) shows output crossing before E at the selected cursor points. A causal positive propagation delay cannot be established by taking the absolute difference. Re-measure using one sensitized input transition at a time. The reported compound-gate mean is therefore not a validated physical delay. The inverter mean from rounded displayed values is about 8.43 ps; the report lists 8.45 ps.

The ~102 pW screenshot (p.8) is an instantaneous supply-power sample, not a time average. The reported 24 µm² is consistent with summed nominal channel areas if all eight NMOS are 1×1 µm and all eight PMOS are 2×1 µm; it is not physical layout area. The compound-gate schematic does not explicitly specify W/L, so the assumed dimensions are not independently confirmed. No extracted layout, DRC/LVS, process-specific PDK, or silicon measurement is supplied.

The report's page 5 text names an inconsistent A/C series pair in the pull-down description. The reconstructed circuit follows the intended Boolean expression: E in series with parallel AB, C·D_bar, and F branches; the PUN is its dual. The original schematic labels the A/B and C/D_bar branches consistently with the intended function. The reconstructed netlist remains a separate educational testbench; it is not an exact export of the original schematic.

The new testbenches use illustrative Level-1 model cards and explicit capacitive loads. Run LTspice before quoting new numeric results. The included CSV contains expected Boolean outputs, not measured analog samples.
