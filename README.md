# Transistor-Level CMOS Logic Design using LTspice

**Complementary CMOS • Digital VLSI • SPICE transient analysis**

A transistor-level digital design project exploring static CMOS logic, pull-up/pull-down network synthesis, transient waveforms, and timing characterization. Developed by Sara Alshehri as part of graduate VLSI design coursework (May 2026).

## Designs

| Circuit | Function | Transistors |
|---|---|---:|
| CMOS inverter | Y = NOT(A) | 2 |
| Compound CMOS gate | Y = E · (AB + C·NOT(D) + F) | 16 (8 PMOS, 8 NMOS) |

The compound gate consists of an input inverter, a 12-transistor complementary logic network producing `Y_bar`, and an output inverter. The NMOS network places E in series with the parallel branches AB, C·NOT(D), and F. The PMOS network is its complementary dual.

## Original LTspice evidence

### CMOS inverter

![Inverter schematic and transient waveform](results/figures/inverter-transient.png)

The 2.5 V input is inverted by complementary PMOS/NMOS switching. The original [LTspice inverter schematic](circuits/inverter_original.asc) is included unchanged: PMOS W/L = 2 µm / 1 µm, NMOS W/L = 1 µm / 1 µm, and a 50 ns transient analysis with a 100 ps maximum time step. The input uses a 0–2.5 V pulse with 100 ps rise/fall times, 10 ns on-time and 30 ns period.

### Six-input compound gate

![Original LTspice compound gate schematic](results/figures/compound-schematic.png)

![Original six-input transient waveform](results/figures/compound-transient.png)

E acts as a global enable. With E low, Y is low. With E high, Y depends on AB, C·NOT(D), or F.

The original [compound-gate LTspice schematic](circuits/compound_gate_original.asc) is included unchanged. It contains 8 PMOS and 8 NMOS devices, a 2.5 V supply, six pulse sources with periods of 20, 40, 80, 160, 320 and 640 ns, and a 1.28 µs transient analysis with a 100 ps maximum time step. No explicit transistor dimensions, model cards, or output load are specified in this original schematic. The reconstructed testbench uses a different stimulus schedule and explicit models, dimensions and loads.

## Characterization

| Metric | Inverter | Compound gate |
|---|---:|---:|
| Supply voltage | 2.5 V | 2.5 V |
| Reported low-to-high delay | 2.2 ps | 11.93 ps |
| Reported high-to-low delay | 14.66 ps | 3.71 ps* |
| Reported average delay | 8.45 ps | 7.82 ps* |

*Values transcribed from the original report, not reproduced by this repository. The compound falling-edge measurement uses an absolute cursor difference and is not a verified causal delay. The original power reading is a point sample, not average power. See [measurement notes](docs/measurement-notes.md) for model, area, and timing limitations.*

## Reproduce / explore

1. Install [LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html).
2. Open `circuits/inverter_original.asc` or `circuits/compound_gate_original.asc` in LTspice to inspect and run the original designs, or open `circuits/inverter.cir` and `circuits/compound_gate.cir` for the reconstructed, explicitly loaded testbenches. Neither original schematic contains explicit model cards or an output load.
3. Plot `V(in)` and `V(out)` for the inverter; plot `V(a)` through `V(f)`, `V(y_bar)` and `V(y)` for the compound gate. Open the SPICE error log to inspect `.meas` results. For the reconstructed compound-gate testbench only, compare the 64 `.meas` sampled outputs with the expected CSV using 1.25 V as a logic threshold. The original schematic uses a different pulse schedule and has no `.meas` directives.
4. To verify Boolean topology without a simulator, run:

```bash
python3 scripts/check_logic.py
```

The Python check models MOSFETs as ideal switches and tests all 64 compound-gate input combinations. It does not establish analog timing, noise margins, or power.

**Reproducibility status:** original simulation screenshots and both original `.asc` files are preserved byte-for-byte. The `.cir` files are separately reconstructed educational testbenches with illustrative models and added loads. No analog simulations have been executed in this packaging environment. Original explicit model cards and raw simulation data are still unavailable.

## Repository layout

```text
circuits/
  inverter_original.asc       Original LTspice inverter schematic
  compound_gate_original.asc  Original LTspice compound-gate schematic
  inverter.cir            Reconstructed inverter testbench
  compound_gate.cir       Reconstructed compound-gate testbench
results/figures/          Original report screenshots
results/expected_truth_table.csv
scripts/check_logic.py    Ideal-switch topology verification
docs/measurement-notes.md Measurement provenance and limitations
```

## Future work

- Re-measure propagation delay with a sensitized single-input transition and controlled load.
- Sweep transistor sizing, output capacitance and supply voltage.
- Characterize average power, static leakage and switching energy separately.
- Implement a layout using a documented PDK and perform DRC, LVS and parasitic extraction.

## Author

Sara Alshehri — Computer Engineering | Digital IC Design | VLSI
