# floor-heating

[Polski](README.md) · **English**

Underfloor heating control using ESPHome and Home Assistant, with one controller at each manifold.

## Documentation

- [Mounting and wiring on a 300 × 200 mm plate](docs/README-schematic.en.md) · [Layout](docs/manifold-layout.svg) · [Wiring](docs/manifold-wiring.svg) · [XH breakout and DS18B20 probes](docs/manifold-xh.svg) · [Three-page A4 printout](docs/manifold-assembly.pdf)
- [System design and acceptance criteria](docs/superpowers/specs/2026-10-30-floor-heating-manifold-design.en.md)
- [Controller wiring and schematic legend](docs/README-schematic.en.md) · [A3 schematic](docs/floor-heating-manifold.en.pdf) · [KiCad project guide](docs/kicad/floor-heating-manifold/README.en.md)
- [HLK-10M05 power board with F1, F2 and two nine-way L/N terminal blocks](docs/kicad/hlk-10m05/README.en.md) · [Board schematic](docs/kicad/hlk-10m05/hlk-10m05.en.pdf) · [1:1 fit check](docs/kicad/hlk-10m05/hlk-10m05-1to1.en.pdf)
- Phase 1 bill of materials: [Excel workbook](docs/bom/floor-heating-manifold-phase1.en.xlsx) · [CSV](docs/bom/floor-heating-manifold-phase1.en.csv) · [CSV notes](docs/bom/floor-heating-manifold-phase1-notes.en.csv). You can upload the workbook to Google Drive and optionally save it as a Google Sheet.

**Check PS1 polarity before assembly.** On the power board, **pin 3 = −Vo and pin 4 = +Vo**. The overview schematic uses the opposite pin numbers. Follow the power board documentation and check the markings on the actual module.
