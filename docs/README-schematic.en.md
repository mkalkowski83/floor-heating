# Wiring diagram — upstairs module

[Polski](README-schemat.pl.md) · **English**

[A3 schematic PDF](floor-heating-manifold.en.pdf) · [KiCad project](kicad/floor-heating-manifold/floor-heating-manifold.kicad_pro) · [Project guide](kicad/floor-heating-manifold/README.en.md)

The diagram shows one manifold controller. The downstairs module uses the same circuit. Component references and net names match the shared KiCad project. `ZAW1`–`ZAW8` identify valves 1–8; `POMPA` means pump.

## Schematic legend

| Reference | Part | Function |
|---|---|---|
| J1 | 230 V terminal | Mains input L / N |
| F1 | T1A fuse | HLK supply (PS1) only, not the valve actuators |
| F2 | T2A fuse | Live feed `L_OBC` for valve actuators and pump |
| PS1 | HLK-10M05 | 5 V / 2 A AC/DC supply. `+Vo` → `+5V`, `-Vo` → `GND` |
| U1 | ESP32 DevKit V1 | Controller. VIN from the HLK `+5V` output; 3.3 V logic |
| U2 | 8-channel 5 V relay module | K1–K8, JD-VCC–VCC jumper removed |
| U3 | 2-channel 5 V relay module | K9 pump and K10 RT, jumper removed |
| U4 | DS18B20 | Surface-mounted manifold flow temperature sensor |
| U5 | DS18B20 | Surface-mounted manifold return temperature sensor |
| C1 | 100 nF / 50 V | Across +5 V and GND at the HLK output (PS1). Never connect to 230 V |
| D1 | Red LED | Lights when the HLK supplies +5 V. In series with R2 |
| R2 | 1 kΩ | Sets D1 current to about 3 mA |
| C2 | 100 nF / 50 V | Across +5 V and GND near ESP VIN (U1) |
| R1 | 4.7 kΩ | Pulls the 1-Wire bus up to 3.3 V |
| J2–J9 | 2-pole terminals | ZAW1–ZAW8. Pin 1 (left) = switched live from NO, pin 2 (right) = wire to N block |
| J10 | 2-pole terminal | Pump, reserved. Pin 1 = switched live from NO, pin 2 = wire to N block |
| J11 | 2-pole terminal | Boiler RT dry contact. Pin 1 = NO, pin 2 = COM. No 230 V |
| J12–J19 | N block on AC board | One per valve. Pin 1 to pin 2 of the corresponding ZAW1–ZAW8 terminal, pin 2 to common `N_OBC` |
| J20 | N block on AC board | Pin 1 to pump terminal pin 2, pin 2 to common `N_OBC` |
| J21–J28 | L block on AC board | One per relay K1–K8. Pin 1 to relay COM, pin 2 to common `L_OBC` |
| J29 | L block on AC board | Pin 1 to pump relay COM (K9), pin 2 to common `L_OBC` |

## Board layout and interconnections

The [revision D HLK-10M05 board](kicad/hlk-10m05/README.en.md) combines the power supply and L/N distribution. Individual terminals J12–J20 in this diagram correspond to pins 1–9 of PCB connector J12. J21–J29 correspond to pins 1–9 of PCB connector J21. **For assembly, use the PCB's PS1 numbering (3 = −Vo, 4 = +Vo)**, not the reversed pin numbers in the controller overview.

**Relay contacts K1–K9 and load terminals J2–J10 also carry 230 V.** Keep them and their wiring separate from the ESP, 1-Wire bus and boiler RT circuit. Removing F1 does not isolate the live terminal block.

| Board | Parts |
|---|---|
| AC (230 V) | J1, F1, F2, MOV, PS1 (HLK-10M05), C1, D1 + R2, J30 (+5 V/GND), L and N blocks (J12–J29) |
| Controller and relay modules (also 230 V) | U1 (ESP32), U2, U3, C2, R1, U4, U5 and 2-pole terminals J2–J11 |

Connections between boards:

- From J30 on the AC board to the ESP and relay modules: pin 1 = `+5V`, pin 2 = `GND`.
- `L_OBC`: nine wires from the L block (J21–J29) to COM on K1–K9.
- Relay NO contacts to pin 1 of J2–J10 and then to the actuators and pump. Neutral from J12–J20 to pin 2 of each corresponding load terminal.

## Wire sizes and identification

For 230 V wiring, the design specifies stranded H07V-K (450/750 V) with ferrules at screw terminals. Use the conductor colours required by local standards, not the diagram colours. The entries for internal AC board wiring apply to wired builds; on the dedicated PCB these connections are copper traces.

| Circuit | Cross-section | Colour | Notes |
|---|---|---|---|
| J1: L and N from distribution board | 1.5 mm² | Brown / blue | RCBO protection in the distribution board |
| PE from distribution board to mounting plate | 1.5 mm² | Green/yellow | Metal plate, no connection to `GND` or `N` |
| `AC/L`: F1 to HLK input | 0.75 mm² | Brown | HLK branch, T1A fuse |
| `N_OBC`: J1 to N block (J12–J20) | 1.5 mm² | Blue | Load neutral |
| `L_OBC`: F2 to L block (J21–J29) | 1.5 mm² | Brown | Common feed, T2A fuse |
| N block to valves and pump (pin 2 of J2–J10) | 0.75 mm² | Blue | Pump J10: 1.5 mm² |
| L block to COM on K1–K9 | 0.75 mm² | Brown | Pump K9: 1.5 mm² |
| Relay NO contacts to J2–J10 | 0.75 mm² | Brown | Pin 1 of the 2-pole terminal |
| `+5V` and `GND` from J30 to ESP and relays | AWG22 (0.33 mm²) | Red / black | JST-XH 2.50 mm, XHP-2 housing, two SXH-001T-P0.6N contacts |
| RT: J11 dry contact | 0.5 mm² | Distinct from mains colours | No mains voltage |
| DS18B20: `+3V3`, `GND`, `DQ` | 0.5 mm², 3 cores | Red / black / green | 1–2 m, twisted pair or screened cable |

- Do not connect `GND` to `N` or `PE`.
- Bond the metal mounting plate in this design to PE. Use nylon standoffs for the logic boards.
- The diagram uses olive, blue, black and red for readability only. Follow applicable wiring standards for the installation.

## Nets

| Name | Meaning |
|---|---|
| `L` / `N` | Mains at J1 |
| `AC/L` / `AC/N` | HLK input, with F1 in the live conductor |
| `L_OBC` | Live after F2. Pin 2 of each J21–J29 terminal shares one bus; each pin 1 feeds COM on its own relay K1–K9. NO feeds pin 1 of the valve or pump terminal. RT (K10) is not on this bus |
| `N_OBC` | Load neutral from J1. Pin 2 of each J12–J20 terminal shares one bus; each pin 1 runs to the corresponding valve or pump terminal. Do not connect to `GND` |
| `+5V` | HLK output: ESP VIN, coil JD-VCC and D1 via R2 |
| `+3V3` | ESP output: optocoupler VCC and DS18B20 pull-up. Never apply 5 V to GPIO |
| `GND` | Logic ground |

## Schematic colours

Each wire takes the colour of its net. These four colours are reserved and must not be used for GPIO:

| Net | Colour | Hex |
|---|---|---|
| Live: `L`, `L_OBC`, `AC/L`, K1–K9 COM/NO and wire to pin 1 of each valve or pump terminal | Olive | `#484800` |
| Neutral: `N`, `N_OBC`, `AC/N` and wire to pin 2 of each valve or pump terminal | Blue | `#0000FF` |
| `GND` | Black | `#000000` |
| `+5V`, VCC and `+3V3` | Red | `#FF0000` |

The RT dry contact (K10, J11) is neither live nor neutral and uses the default line colour. Each GPIO uses its own colour:

| GPIO | Colour | Hex |
|---|---|---|
| IO4, 1-Wire | Green | `#008000` |
| IO16, K1 | Orange | `#FF8000` |
| IO17, K2 | Purple | `#800080` |
| IO18, K3 | Teal | `#008080` |
| IO19, K4 | Pink | `#FF1493` |
| IO21, K5 | Indigo | `#4B0082` |
| IO22, K6 | Brown | `#8B4513` |
| IO23, K7 | Light blue | `#1E90FF` |
| IO25, K8 | Lime green | `#32CD32` |
| IO26, K9 pump | Magenta | `#C71585` |
| IO27, K10 RT | Goldenrod | `#DAA520` |

## GPIO

Relay inputs are active low: GPIO = 0 energises the relay.

| GPIO | Function |
|---|---|
| 16, 17, 18, 19, 21, 22, 23, 25 | K1–K8, normally closed 230 V valves |
| 26 | K9, pump (not connected in phase 1) |
| 27 | K10, NO–COM dry contact to RT (Vaillant VC 15CS/1-5) |
| 4 | 1-Wire, U4 and U5 |

For K1–K8, COM receives live and NO feeds the actuator. The other actuator wire goes to `N_OBC`. Energising the actuator opens the valve. Keep K10 free of 230 V and do not connect it to Burner off.

## Notes from the KiCad sheet

**Sheet title:** ESP32 + HLK-10M05 + 8 + 2 relays + 2 × DS18B20. JD-VCC jumper removed. Logic VCC = 3.3 V. Coils = 5 V.

**Relays and RT:** K10 RT is a dry contact. No 230 V. Do not use Burner off. Leave relay NC contacts unconnected. For K1–K9, NO is switched live and the other load terminal is neutral.

**Module notes:**

- The upstairs and downstairs modules use the same circuit. Remove the JD-VCC–VCC jumpers on U2 and U3.
- +5 V (HLK +Vo) feeds ESP VIN and coil JD-VCC. VCC next to IN comes from ESP +3V3. Keep 5 V off GPIO. Do not use USB and the HLK +5 V supply simultaneously when programming.
- Keep the HLK in a closed enclosure. F1 protects only the HLK; F2 protects the load branch. Logic GND is separate from mains N.
- Active low: GPIO = 0 energises the relay. K1–K8 operate normally closed 230 V valves. COM = L, NO = actuator, second actuator wire = N. Energised actuator = open valve.
- K9 is reserved for the pump and left disconnected in phase 1. K10 is a NO–COM dry contact for RT (VC 15CS/1-5). Never apply 230 V. Reserve Burner off for the underfloor heating high-limit thermostat (Maximalthermostat).
- Firmware fallback without HA or Wi-Fi: valves and pump (if fitted) ON, heat demand (HD) OFF.
- Two DS18B20 sensors share the 1-Wire bus on GPIO4 with a 4.7 kΩ pull-up to 3.3 V. Surface-mount them on the manifold flow and return headers.
