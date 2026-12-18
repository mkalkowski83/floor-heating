# HLK-10M05 — 5 V supply and L/N screw terminals, revision D

[Polski](README.pl.md) · **English**

[KiCad project](hlk-10m05.kicad_pro) · [Schematic PDF](hlk-10m05.en.pdf) · [A4 fit check at 1:1](hlk-10m05-1to1.en.pdf)

This is the AC board in the [controller wiring diagram](../../README-schematic.en.md). The live input at J1 feeds two separately fused branches: **F1 → HLK → J30 (5 V DC)** and **F2 → J21 (230 V AC)**. J12 distributes neutral from J1. The ESP, relay modules and load terminals J2–J11 are off-board. The HLK supplies up to 2 A in total, including D1, subject to the manufacturer's temperature derating.

**This prototype has not been approved for mains use.** Before fabrication and commissioning, have a qualified person review the design and assembly. Check insulation, environmental conditions, fuse ratings and breaking capacity, MOV thermal protection, covers, cable strain relief and protection against electric shock. ERC and DRC do not replace these checks or electrical tests. Never energise an exposed board from the mains.

## PCB fabrication specifications — revision D

| Parameter | Specification |
|---|---|
| Scope | Bare PCB, no component assembly |
| Finished dimensions | 130 × 90 mm after routing |
| Laminate | FR-4, nominal thickness 1.6 mm |
| Copper | Two layers, 35 µm finished thickness on each side after plating |
| Solder mask and silkscreen | Green mask on both sides, white silkscreen on the component side only |
| Pad finish | Lead-free HASL |
| Plated through holes (PTH) | 40, including 4 × Ø1.5 mm for F1 and F2 |
| Non-plated through holes (NPTH) | 4 × Ø3.2 mm for M3 mounting hardware |
| Profiling | Route the outline in the `.gm1` file; no V-scoring |
| Panelisation | Individual board, no panel or tooling rails |

Specify the quantity and lead time separately for each order.

### Fabrication files

All options use the same Gerber X2 files: copper and solder mask on both sides, top silkscreen and board outline. Choose one set:

- [Gerbers and drills (ZIP)](fabrication/hlk-10m05-D-gerber-drill.zip) — separate metric Excellon files for PTH and NPTH.
- [Gerbers, drills and KiCad source (ZIP)](fabrication/hlk-10m05-D-gerber-drill-kicad.zip) — the same set plus the `.kicad_pcb` file.
- [Gerbers only (ZIP)](fabrication/hlk-10m05-D-gerber.zip) and [separate drill file (DRL)](fabrication/hlk-10m05-D.drl) — one metric Excellon file containing both PTH and NPTH.

Use only revision D files together. Check the `REV D` silkscreen, **2.50 mm** pitch at J30 (5.08 mm in revision C), two holes per fuse holder and four non-plated M3 holes in the fabrication preview. Regenerate all sets after changing the board.

## 230 V load terminals

Each block has nine screw terminals connected by a common PCB trace. No external jumpers are needed. The individual terminals in the controller schematic map to the two blocks on this board as follows:

| PCB terminal | Controller schematic | Off-board connection |
|---|---|---|
| J21 pins 1–8 (`L_OBC`) | J21–J28 | COM of K1–K8; each relay's NO contact goes to pin 1 of the corresponding J2–J9 |
| J12 pins 1–8 (`N`) | J12–J19 (`N_OBC`) | Pin 2 of the corresponding J2–J9, neutral for actuators Z1–Z8 |
| J21.9 and J12.9 | J29 and J20 | Reserved for the pump: K9 COM and neutral to J10.2 respectively; K9 NO to J10.1 |

Viewed from the component side with J1 on the left, the top (L) block reads **K9 → K1** from left to right. The bottom (N) block reads **Z1 → Z8, P**. The wire entries face outwards. The silkscreen warning `UWAGA 230 V` means “Warning: 230 V”.

**J21 carries unswitched live after F2**, including the spare terminal, even when all relays are off or F1 has blown. Connecting an actuator directly across the two blocks would bypass its relay. Never connect either block to VCC, JD-VCC, GPIO or the K10/RT dry contact.

F2 is shared across all channels; its 2 A rating is not per channel. Before using the spare channel, check the combined load, inrush current, relay contact ratings and isolation between K9 and RT. There is no PE bus on this PCB. Route protective earth separately to any load that needs it, never via N, GND or a relay. An unlit D1 does not prove that mains voltage is absent.

## Polarity and assembly

View the component side with J1 on the left:

- **J1:** top pin 1 = L, bottom pin 2 = N. F1 is in the live conductor. RV1 is across the PS1 input **after** F1.
- **F2 at the top (T2A), F1 below (T1A).** Both holders are horizontal. Their centrelines are 12 mm apart, leaving a nominal 3 mm between covers. Test-fit both covers and check access with wiring in place. The open PTF/15 holder is rated IP00. A cover does not replace the enclosure. Isolate the entire unit and verify the absence of voltage before replacing a fuse.
- **PS1:** left pins 1 = AC/L and 2 = AC/N; right **top pin 3 = −Vo (GND), bottom pin 4 = +Vo (+5 V)**. See the [Hi-Link drawing, last page, TOP](https://agelectronica.lat/pdfs/textos/H/HLK-10M05.PDF). The `floor-heat:HLK_10M05` symbol in the controller overview reverses the output pin numbers. Do not reuse it on this PCB.
- **J30:** top pin 2 = GND (black), bottom pin 1 = +5 V (red). The plug mates perpendicular to the PCB. Leave room above it for wiring and removal. Check the disconnected harness pinout with a meter, even for a prewired plug. Do not bridge GND to N or PE, or power the controller from USB and the HLK at the same time.
- **D1:** square pad 1 = cathode (K, GND), pad 2 = anode (A, through R2 to +5 V). This board uses `Device:LED`, not the symbol in the controller overview. C3: positive lead at the bottom, negative stripe at the top. C1 is non-polarised.

Print the fit check at **100% without fitting to the page**. Confirm the 130 mm width with a ruler before placing the actual parts on the printout. Check the module markings, PS1 pin spacing, terminal blocks, fuse holders and varistor leads. Do not assume a `-ZJ` variant or a module with different pin spacing will fit.

## Parts per board

| Reference | Part | Dimensions and notes |
|---|---|---|
| J1 | [METZ CONNECT 31171102 / RT13702HBWC](https://media.metz-connect.com/files/171/Data_sheet_311711.PDF), 2 poles | 7.50 mm pitch, wire entry from the left; not 5.08 mm or 7.62 mm |
| F1, F2 | 2 × [PTF/15](https://www.stelvio-kontek.com/download/wesk_catalogo_ptf_singole_bassa.pdf#page=12) and 2 × [BS140 cover](https://www.stelvio-kontek.com/download/wesk_catalogo_ptf_singole_bassa.pdf#page=36); 5 × 20 mm fuses, F1 T1A and F2 T2A, both 250 V AC | Two straight leads, 22.6 mm pitch, Ø1.5 mm holes. Footprint including cover: 26.6 × 9 mm |
| J12, J21 | 2 × [Phoenix Contact MKDS 1,5/9-5,08, part 1715815](https://www.phoenixcontact.com/pl-pl/produkty/zacisk-plytki-drukowanej-nie-wtykowy-mkds-15-9-508-1715815), 9-pole screw terminals | 5.08 mm pitch (not 5.00 mm), Ø1.3 mm holes; check permitted wire size with ferrules |
| RV1 | [Bourns MOV-10D561K](https://www.bourns.com/docs/product-datasheets/mov10d.pdf), straight leads | 7.5 mm pitch, 3.8 mm offset; not the 14D471K in the general BOM |
| PS1 | [Hi-Link HLK-10M05](https://www.hlktech.net/index.php?id=134) | 42.5 mm between rows; 7.8 mm AC pin spacing, 22.6 mm DC pin spacing, Ø1.3 mm holes |
| C1 | Axial ceramic, 100 nF / 50 V | 10 mm pitch, body up to 5.1 × Ø3.1 mm, DC side only |
| C3 | Electrolytic, 220 µF / 25 V | Ø10 mm, 5 mm pitch; additional output filtering. C2 stays next to the ESP |
| R2, D1 | 1 kΩ / 0.25 W and red Ø3 mm LED | Axial R2, 10.16 mm pitch; D1, 2.54 mm pitch. Indicates power, not its exact voltage |
| J30 | [JST-XH B2B-XH-A](https://www.jst-mfg.com/product/pdf/eng/eXH.pdf), 2 poles | Vertical through-hole header without boss, 2.50 mm pitch, two Ø1.0 mm holes, 7.4 mm wide |
| J30 harness | 1 × XHP-2, 2 × SXH-001T-P0.6N | Stranded AWG22 (0.33 mm²), insulation OD 1.3–1.9 mm. JST rating: 3 A with AWG22; supply limit remains 2 A including D1 |

F1 and RV1 follow the tables in [Hi-Link V2.0, sections 5 and 8](https://manuals.plus/m/ed15d335b4c8a62cc636578c5012878cceebac918034cf12f70a3d9dac4b3176.pdf). Earlier editions differ, including the fuse recommendation. Check the edition for your module. The basic board omits the X2 capacitor and common-mode choke from the manufacturer's EMC filter example. Verify EMC on the complete device.

## Layout and verification

- Two-layer 1.6 mm FR-4 with 35 µm copper. The 130 × 90 mm board has four Ø3.2 mm non-plated holes for M3 standoffs, 5 mm from the edges, on a 120 × 80 mm pattern. Allow room for wiring on all four sides.
- Trace widths: 2 mm for L/N distribution and load feeds, 1.2 mm for the supply's AC branch, 2 mm for main DC and 0.5 mm for the indicator. A 22 mm strip under PS1 excludes copper on both layers. The [design rules](hlk-10m05.kicad_dru) check clearance and creepage: 4 mm between distinct AC nets and 10 mm between AC and DC. These design targets do not establish regulatory compliance.
- Keep `.kicad_pro`, `.kicad_dru`, `fp-lib-table` and `HLK_Supply.pretty/` together. The local footprints cover F1, F2 and RV1. Other parts use standard KiCad 7.0.11 libraries. The design was checked in KiCad 10.0.9. Compare dimensions before updating footprints from newer libraries.

Run the checks from this project directory. The English PDF exporter uses temporary copies and leaves the original Polish drawings and fabrication files unchanged.

```sh
kicad-cli sch erc --exit-code-violations -o /tmp/hlk-erc.rpt hlk-10m05.kicad_sch
kicad-cli pcb drc --schematic-parity --all-track-errors --exit-code-violations -o /tmp/hlk-drc.rpt hlk-10m05.kicad_pcb
python3 ../export_english.py
```
