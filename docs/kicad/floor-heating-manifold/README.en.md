# KiCad — underfloor heating controller

[Polski](README.pl.md) · **English**

Wiring diagram for the upstairs module: ESP32 DevKit V1, HLK-10M05, 8 + 2 relay channels and two DS18B20 sensors.

[Schematic legend and PDF](../../README-schematic.en.md)

## Opening the project

Open [floor-heating-manifold.kicad_pro](floor-heating-manifold.kicad_pro) with the project symbol library [symbols/floor-heat.kicad_sym](symbols/floor-heat.kicad_sym). Run `python3 ../export_english.py` in this directory to regenerate the English PDFs from the shared KiCad sources.

## Connections

The [HLK-10M05 AC board](../hlk-10m05/README.en.md) carries the fuses, 230 V input and two screw terminal blocks: live after F2 (J21–J29) and neutral (J12–J20). Up to nine live wires feed COM on K1–K9. Up to nine neutral wires go to pin 2 of J2–J10. The relay contacts and load terminals also carry 230 V. Neither K10 nor J11 connects to either block.

The HLK supplies +5 V to the ESP 5V/VIN pin and to JD-VCC for the coils on both relay modules. Remove the JD-VCC–VCC jumpers. The VCC pins next to the IN inputs use 3.3 V from the ESP. Never apply 5 V to a GPIO.

Inputs are active low. K1–K8 drive normally closed 230 V actuators (COM = live, NO = actuator). K9 is reserved for the pump. K10 provides a normally open dry contact for the RT input on the Vaillant VC 15CS/1-5 boiler. Keep 230 V off RT and do not use the Burner off terminal.

GPIO assignments: 16, 17, 18, 19, 21, 22, 23 and 25 for valves; 26 for the pump; 27 for heat demand (HD); 4 for the 1-Wire bus.
