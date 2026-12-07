# ChemLearn

ChemLearn is an early-stage, open-source learning project for undergraduate engineering students.
It will collect simple Python tools, worked examples, and visual explanations for core Chemical
Engineering topics.

## Current status

This is a starter version. It currently includes a small heat-transfer calculator; more topics
will be added gradually and checked against standard engineering references.

## First tool: sensible heat duty

For a stream with approximately constant heat capacity:

`Q = m_dot * Cp * (T_out - T_in)`

The included calculator reports the heat duty in kW when mass flow is in kg/s and heat
capacity is in kJ/(kg K).

## Run

Requires Python 3.9 or newer.

```bash
python main.py
```

## Planned improvements

- Heat-transfer calculations and unit conversions
- Fluid mechanics calculators
- Thermodynamics utilities
- Chemical process calculation examples
- Tests and educational explanations

## Contributing

Suggestions, corrections, and beginner-friendly contributions are welcome. Please verify
engineering assumptions and units before using results in design work.

## Disclaimer

This project is for learning and educational practice only. It is not a substitute for
validated engineering software, professional review, or safety-critical calculations.
