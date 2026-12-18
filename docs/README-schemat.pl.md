# Schemat — moduł góra

**Polski** · [English](README-schematic.en.md)

Eksport schematu KiCad (arkusz A3, jeden moduł przy rozdzielaczu):

[floor-heating-manifold.pdf](floor-heating-manifold.pdf)

Źródło: [`kicad/floor-heating-manifold/floor-heating-manifold.kicad_pro`](kicad/floor-heating-manifold/floor-heating-manifold.kicad_pro). Ten sam układ dotyczy modułu dolnego.

## Legenda

| Oznaczenie | Element | Rola |
|---|---|---|
| J1 | Zacisk 230 V | Wejście sieci L / N |
| F1 | Bezpiecznik T1A | Tylko zasilacz HLK (PS1). Nie zasila siłowników |
| F2 | Bezpiecznik T2A | Faza obciążeń `L_OBC`: siłowniki zaworów i pompa |
| PS1 | HLK-10M05 | Zasilacz AC/DC, 5 V / 2 A. `+Vo` → `+5V`, `-Vo` → `GND` |
| U1 | ESP32 DevKit V1 | Sterownik. VIN z `+5V` HLK. Logika 3,3 V |
| U2 | Moduł 8× przekaźnik 5 V | K1–K8, zworka JD-VCC–VCC zdjęta |
| U3 | Moduł 2× przekaźnik 5 V | K9 pompa i K10 RT, zworka zdjęta |
| U4 | DS18B20 | Temperatura zasilania rozdzielacza, montaż przylgowy |
| U5 | DS18B20 | Temperatura powrotu rozdzielacza, montaż przylgowy |
| C1 | 100 nF / 50 V | Filtr przy +5 V / GND na wyjściu HLK (PS1). Nie pod 230 V |
| D1 | LED czerwona | Świeci, gdy HLK daje +5 V. Szeregowo z R2 |
| R2 | 1 kΩ | Prąd diody D1 około 3 mA |
| C2 | 100 nF / 50 V | Filtr przy VIN ESP (U1), między +5 V a GND |
| R1 | 4,7 kΩ | Pull-up magistrali 1-Wire do 3,3 V |
| J2–J9 | Zacisk 2-pin | ZAW1–ZAW8. Pin 1 (lewa) = faza z NO, pin 2 (prawa) = kabel do listwy N |
| J10 | Zacisk 2-pin | Pompa, rezerwa. Pin 1 = faza z NO, pin 2 = kabel do listwy N |
| J11 | Zacisk 2-pin | Suchy styk RT kotła. Pin 1 = NO, pin 2 = COM. Bez 230 V |
| J12–J19 | Zacisk śrubowy listwy N, płytka AC | Po jednym na zawór. Pin 1 = kabel do pinu 2 ZAW1–ZAW8, pin 2 = wspólna linia `N_OBC` |
| J20 | Zacisk śrubowy listwy N, płytka AC | Pin 1 = kabel do pinu 2 pompy, pin 2 = ta sama linia `N_OBC` |
| J21–J28 | Zacisk śrubowy listwy L, płytka AC | Po jednym na kanał K1–K8. Pin 1 = kabel na COM przekaźnika, pin 2 = wspólna linia `L_OBC` |
| J29 | Zacisk śrubowy listwy L, płytka AC | Pin 1 = kabel na COM pompy (K9), pin 2 = ta sama linia `L_OBC` |

## Podział na płytki

[PCB HLK-10M05, rewizja D](kicad/hlk-10m05/README.pl.md) łączy zasilacz i rozdział L/N. Pola J12–J20 odpowiadają pinom 1–9 listwy J12 na PCB, a J21–J29 pinom 1–9 listwy J21. Numerację wyprowadzeń zasilacza przy montażu należy brać z projektu PCB (PS1: 3 = −Vo, 4 = +Vo), nie z symbolu poglądowego sterownika.

**230 V występuje także na stykach przekaźników K1–K9 i zaciskach J2–J10.** Oddzielić je i ich okablowanie od ESP, 1-Wire oraz RT kotła. Wyjęcie F1 nie odłącza listwy L.

| Płytka | Elementy |
|---|---|
| AC (230 V) | J1, F1, F2, MOV, PS1 (HLK-10M05), C1, D1 + R2, złącze J30 (+5 V/GND), listwy L i N (J12–J29) |
| Sterownik i moduły przekaźników (również 230 V) | U1 (ESP32), U2, U3, C2, R1, U4, U5, zaciski 2-pin J2–J11 |

Połączenia między płytkami:

- Z J30 na płytce AC do ESP i przekaźników: pin 1 = `+5V`, pin 2 = `GND`.
- `L_OBC`: 9 kabli z listwy L (J21–J29) na COM przekaźników K1–K9.
- Styki NO przekaźników na zaciskach 2-pin J2–J10 i dalej do siłowników i pompy. Kabel neutralny z listwy N (J12–J20) do zacisku 2-pin siłownika.

## Przewody

Typ dla 230 V: linka H07V-K (450/750 V), zakończona tulejkami na zaciskach śrubowych. Kolory przewodów zgodne z normą, a nie z kolorami schematu:

| Obwód | Przekrój | Kolor | Uwagi |
|---|---|---|---|
| Wejście J1: L i N z rozdzielnicy | 1,5 mm² | brązowy / niebieski | Zabezpieczone RCBO w rozdzielnicy |
| PE z rozdzielnicy do płyty montażowej | 1,5 mm² | żółto-zielony | Płyta metalowa, bez połączenia z `GND` ani `N` |
| `AC/L`: F1 do wejścia HLK | 0,75 mm² | brązowy | Tor HLK, zabezpieczony T1A |
| `N_OBC`: J1 do listwy N (J12–J20) | 1,5 mm² | niebieski | Neutral obciążeń |
| `L_OBC`: F2 do listwy L (J21–J29) | 1,5 mm² | brązowy | Wspólna szyna, zabezpieczona T2A |
| Kable z listwy N do zaworów i pompy (pin 2 J2–J10) | 0,75 mm² | niebieski | Pompa J10: 1,5 mm² |
| Kable z listwy L na COM K1–K9 | 0,75 mm² | brązowy | Pompa K9: 1,5 mm² |
| Zaciski NO przekaźników do J2–J10 | 0,75 mm² | brązowy | Pin 1 zacisku 2-pin |
| `+5V` i `GND` z J30 do ESP i przekaźników | AWG22 (0,33 mm²) | czerwony / czarny | JST-XH 2,50 mm, wtyczka XHP-2, dwa styki SXH-001T-P0.6N |
| RT: suchy styk J11 | 0,5 mm² | dowolny, inny niż 230 V | Bez napięcia sieci |
| DS18B20: `+3V3`, `GND`, `DQ` | 0,5 mm², 3 żyły | czerwony / czarny / zielony | Długość 1–2 m, skrętka lub ekran |

Zasady:

- Nie łączyć `GND` z `N` ani z `PE`.
- Płyta montażowa jest metalowa i musi być podłączona do PE. Dystanse pod płytki logiki muszą być nylonowe.
- Kolory na schemacie (oliwkowy, niebieski, czarny, czerwony) służą tylko do czytelności. W instalacji stosuj normowe.

## Sieci

| Nazwa | Znaczenie |
|---|---|
| `L` / `N` | Sieć na J1 |
| `AC/L` / `AC/N` | Wejście HLK za F1 |
| `L_OBC` | Faza za F2. Na listwie J21–J29 pin 2 jest zwarty w jedną linię, a z pinu 1 idzie osobny kabel na COM kanału K1–K9. Styk NO zostaje na pinie 1 zaworu albo pompy. RT (K10) nie jest na tej linii |
| `N_OBC` | Neutral obciążeń. Przy J1 schodzi na listwę J12–J20: pin 2 tych zacisków jest zwarty w jedną linię, a z pinu 1 idzie osobny kabel do zaworu albo pompy. Nie łączyć z `GND` |
| `+5V` | Wyjście HLK: VIN ESP, JD-VCC cewek i dioda D1 przez R2 |
| `+3V3` | Z ESP: VCC optoizolacji i pull-up DS18B20. Na GPIO nie podawać 5 V |
| `GND` | Masa logiki |

## Kolory przewodów

Każdy przewód dostaje kolor swojej sieci. Te cztery kolory są zarezerwowane i nie wolno ich użyć do GPIO:

| Sieć | Kolor | Hex |
|---|---|---|
| Faza: `L`, `L_OBC`, `AC/L`, styk COM/NO kanałów K1–K9 i kabel na pin 1 zaworu albo pompy | oliwkowy | `#484800` |
| Neutral: `N`, `N_OBC`, `AC/N` i kabel na pin 2 zaworu albo pompy | niebieski | `#0000FF` |
| `GND` | czarny | `#000000` |
| `+5V`, VCC i `+3V3` | czerwony | `#FF0000` |

Suchy styk RT (K10, J11) nie jest fazą ani neutralem, więc zostaje w domyślnym kolorze linii.

Każdy GPIO ma własny kolor, inny niż kolory z tabeli powyżej:

| GPIO | Kolor | Hex |
|---|---|---|
| IO4, 1-Wire | zieleń | `#008000` |
| IO16, K1 | pomarańcz | `#FF8000` |
| IO17, K2 | fiolet | `#800080` |
| IO18, K3 | cyjan | `#008080` |
| IO19, K4 | róż | `#FF1493` |
| IO21, K5 | indygo | `#4B0082` |
| IO22, K6 | brąz | `#8B4513` |
| IO23, K7 | błękit | `#1E90FF` |
| IO25, K8 | limonka | `#32CD32` |
| IO26, K9 pompa | magenty | `#C71585` |
| IO27, K10 RT | złoty | `#DAA520` |

## GPIO

Aktywne stanem niskim: GPIO = 0 załącza przekaźnik.

| GPIO | Wyjście |
|---|---|
| 16, 17, 18, 19, 21, 22, 23, 25 | K1–K8, zawory 230 V NC |
| 26 | K9, pompa (w fazie 1 niepodłączona) |
| 27 | K10, suchy styk NO–COM na RT (Vaillant VC 15CS/1-5) |
| 4 | 1-Wire, U4 i U5 |

K1–K8: COM = faza, NO = siłownik, drugi przewód siłownika na `N_OBC`. Siłownik zasilony = zawór otwarty. K10 bez 230 V i bez zacisku Burner off.

## Notatki ze schematu

Notatki i komentarze przeniesione z arkusza KiCad (bez zmian treści).

**Tytuł arkusza:**

- ESP32 + HLK-10M05 + przekaźniki 8+2 + 2x DS18B20
- Zworka JD-VCC zdjeta. VCC logiki = 3,3 V. Cewki = 5 V.

**Przy przekaźnikach i RT:**

```
K10 RT: suchy styk.
Bez 230 V. Nie Burner off.
```

```
NC niepodłączone.
K1–K9: NO = faza załączana, drugi zacisk = N.
```

**Opis modułu:**

```
Moduł góra. Ten sam układ na moduł dół.
Zworka JD-VCC–VCC zdjęta na U2 i U3.
+5V (HLK +Vo) → VIN ESP i JD-VCC cewek.
VCC przy IN = +3V3 z ESP. Na GPIO nie podawać 5V.
Przy programowaniu nie łączyć USB z +5V naraz.
HLK w zamkniętej obudowie. F1 tylko dla HLK, F2 dla siłowników.
GND logiki nie łączy się z N sieci.

Aktywne LOW: GPIO = 0 załącza przekaźnik.
K1–K8 zawór 230V NC. COM = L, NO = siłownik, drugi przewód na N.
Siłownik zasilony = zawór otwarty.
K9 pompa, rezerwa, w fazie 1 niepodłączona.
K10 suchy styk NO–COM na zacisk RT (VC 15CS/1-5).
Nie podawać 230V. Nie używać Burner off
(zarezerwowany pod Maximalthermostat podłogówki).
Failsafe firmware, brak HA/Wi-Fi: zawory i pompa ON, HD OFF.

2× DS18B20, 1-Wire GPIO4, 4,7 kΩ do 3,3 V.
Zasilanie i powrót rozdzielacza, montaż przylgowy.
```
