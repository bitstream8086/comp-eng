# EEE-201 simulation netlists

These ngspice netlists are computational teaching models for EEE-201. They
are not physical circuit plans, assembly instructions, electrical safety
guides or measured evidence. Do not translate them into real-world wiring.

## Tool

Use ngspice 47 or a compatible ngspice release, and record the installed
version. The reference files use the standard ngspice batch interface.

## Run

From this directory, run one file at a time:

```sh
ngspice -b dc_network.cir
ngspice -b thevenin_load.cir
ngspice -b rc_step.cir
ngspice -b rl_step.cir
ngspice -b rlc_damped.cir
ngspice -b rc_ac_sweep.cir
```

The transient and AC decks write data tables into the current working
directory. Keep generated `.dat` output separate from the version-controlled
source netlists. Preserve the actual console output and generated data files
when recording a run.

## Analytical checks (model predictions)

- `dc_network.cir`: the 3 kΩ and 6 kΩ branches have 2 kΩ equivalent
  resistance. With the 2 kΩ series resistor, the output node is predicted
  to be 6 V. Predicted branch currents are 2 mA and 1 mA.
- `thevenin_load.cir`: the unloaded divider has Vth = 6 V and Rth = 1 kΩ.
  With a 2 kΩ load, the predicted terminal voltage is 4 V and the load
  current is 2 mA.
- `rc_step.cir`: the ideal time constant is 10 ms. At t = tau the capacitor
  voltage is predicted to have completed about 63.2% of the 5 V step.
- `rl_step.cir`: the ideal time constant is 0.1 ms and the final current is
  predicted to be 50 mA.
- `rlc_damped.cir`: the model parameters are selected for qualitative
  underdamped response; no exact transient waveform is claimed in this
  README.
- `rc_ac_sweep.cir`: the ideal first-order RC characteristic frequency is
  approximately 1.59 kHz; at this frequency the ideal magnitude ratio is
  1/sqrt(2) and phase is -45 degrees.

These are analytical predictions from the ideal component models, not
simulator output or physical measurements. Numerical output can depend on
solver settings and simulator versions.
