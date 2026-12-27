# Schemat — moduł góra

**Polski** · [English](README-schematic.en.md)

[Montaż i połączenia — 3 strony A4](manifold-assembly.pdf) · [Schemat elektryczny KiCad A3](floor-heating-manifold.pdf) · [Lista zakupów](bom/floor-heating-manifold-phase1.xlsx)

<!-- Eksport z docs/: rsvg-convert -f pdf -w 297mm -h 210mm -o manifold-assembly.pdf manifold-layout.svg manifold-wiring.svg manifold-xh.svg -->

Źródło: [`kicad/floor-heating-manifold/floor-heating-manifold.kicad_pro`](kicad/floor-heating-manifold/floor-heating-manifold.kicad_pro). Ten sam układ dotyczy modułu dolnego.

## Rozmieszczenie na płycie 300 × 200 mm

![Prototyp: HLK po lewej, WAGO pośrodku, ESP32 i XH po prawej, przekaźniki poniżej oddzielnego kanału DC](manifold-layout.svg)

Rysunek pokazuje **trasy wiązek, nie szablon wiercenia ani kolejność pinów**. Na prototypie z wejściem J1 po lewej górna listwa niebieska to N, dolna zielona to L za F2. Na [PCB rew. D](kicad/hlk-10m05/README.pl.md) u góry jest L, u dołu N. Potwierdź funkcje pomiarem ciągłości przy odłączonym zasilaniu, nie kolorem ani położeniem.

1. Przymierz moduły, wtyki, uchwyty WAGO i pokrywy w zamkniętej obudowie. Preferowana płyta izolacyjna bez miedzi. **Jednostronny laminat z miedzią ma przewodzący spód**: nie używaj go jako szyny ani izolacji. Przed użyciem elektryk musi ocenić ochronę przed dotykiem, mocowania, odstępy i PE. Same dystanse akrylowe tego nie zapewniają. Dobierz izolacyjne dystanse i śruby do otworów, wystających lutów i temperatury pracy.
2. HLK u góry po lewej, białe wyjście XH w stronę WAGO. ESP32 zostaw w podstawce z zaciskami śrubowymi, anteną przy krawędzi z dala od miedzi i przewodów. Zostaw dostęp do USB. Niebieska płytka XH pod ESP służy **tylko do 1-Wire**, nie do rozdziału 5 V.
3. U2 i U3 zamontuj wejściami IN do góry, stykami do dołu. Zaciski J2–J9 umieść przy wyjściu przewodów siłowników, poza korytkiem; J11 i przewód RT osobno z prawej. Nie wyznaczaj numeru kanału na podstawie położenia kostki.
4. Korytka grzebieniowe z pokrywą (szer. × wys.): **25 × 40 mm** na 230 V z lewej i pod U2, **15 × 30 mm** na DC i GPIO nad przekaźnikami. To wymiary do przymiarki, nie gwarancja pojemności. Sprawdź miejsce na łuki, zdjęcie pokrywy i docelowe osiem obwodów. Jeśli brakuje miejsca, powiększ obudowę zamiast łączyć trasy. Podstawki i opaski mocują wiązki DC; przy wejściu kabli zastosuj niezależne odciążenie.

### Wariant z dostępem do USB od góry

Jeśli wtyk USB koliduje z płytką XH, **obróć ESP32 razem z adapterem o 180° w płaszczyźnie płyty**, jak w prawym dolnym rogu rysunku. Nie odwracaj samego modułu w podstawce: piny zasilania trafiłyby na inne styki. Numery GPIO się nie zmieniają. Przewody podłączaj według nadruków, nie według strony adaptera.

Przed wierceniem przymierz wtyk i łuk kabla przy górnej ściance. Antena będzie teraz skierowana ku XH, więc zostaw przy niej wolne miejsce bez przewodów i miedzi. W razie potrzeby przesuń XH i sprawdź zasięg Wi-Fi przy zamkniętej obudowie. Przed podłączeniem USB odłącz zasilanie sieciowe i zewnętrzne 5 V.

## Połączenia prototypu — faza 1

![Rozdział zasilania W1–W3, GPIO do IN, rezystor 1-Wire, styki siłowników i odseparowany RT](manifold-wiring.svg)

### Rozdział zasilania

Każda z trzech WAGO 221-415 w uchwycie ma pięć połączonych miejsc. **Jedna żyła na miejsce, jedna sieć na złączkę.** Numery są umowne. Razem 13 końców przewodów; sygnały GPIO omijają WAGO. Limit HLK to 2 A łącznie, nie na odgałęzienie.

| Złączka | 1 — zasilanie | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| W1 · +5 V | HLK XH +5 V | U1 VIN | U2 JD-VCC | U3 JD-VCC | wolne |
| W2 · GND | HLK XH GND | U1 GND | U2 GND | U3 GND | S0 GND |
| W3 · +3,3 V | U1 3V3 | U2 VCC | U3 VCC | S0 VDD | wolne |

Prowadź osobne pary AWG22 z W1/W2 do ESP i każdego modułu, nie przez ESP do cewek. C2 umieść lokalnie przy VIN i GND. Linie sterujące i +3,3 V: AWG24, tulejki dopasowane do zacisków adaptera. Oznacz napięcia na obu końcach.

### Wtyczki przekaźników

Przy odłączonym zasilaniu zdejmij **obie zworki JD-VCC–VCC**. Sprawdź raster 2,54 mm, nadruki i ciągłość pomiędzy dwoma pinami GND na każdym module. Poniższy wariant zakłada wspólną masę na każdej płytce oraz wejścia zgodne z 3,3 V. Jeśli masy są rozdzielone lub brak potwierdzenia zgodności, nie zwieraj ich w ciemno i nie podłączaj GPIO przed sprawdzeniem schematu modułu.

| Obudowa żeńska Dupont | Obsada według nadruków, nie kierunku patrzenia |
|---|---|
| 2 × 1×3, U2 i U3 | JD-VCC z W1 i GND z W2. Pozycja VCC pusta. |
| 1×10, U2 | IN1–IN8 kolejno z GPIO 16, 17, 18, 19, 21, 22, 23, 25; VCC z W3. GND pusty. |
| 1×4, U3 | IN1 z GPIO26, IN2 z GPIO27; VCC z W3. GND pusty. |

To 16 styków (4 + 9 + 3) z 30 w zestawie. GPIO16/17 na adapterze mogą być opisane RX2/TX2. Nie podawaj 5 V na wejścia ESP. Przed dołączeniem USB odłącz zewnętrzne zasilanie.

### Rozgałęźnik XH i sondy

![Widok od strony gniazd: S0 do sterownika, S1 do sondy zasilania U4, S2 do sondy powrotu U5 i wspólny R1](manifold-xh.svg)

Ustaw płytkę **gniazdami do siebie, S0 u góry**. Proponowana kolejność od lewej w każdym gnieździe to **VDD, DQ, GND**, dalej puste miejsca. To umowny układ dla tej płytki, nie fabryczna numeracja XH. Przy lutowaniu od spodu uwzględnij lustrzane odbicie. Przed zaciśnięciem styków sprawdź raster, liczbę pozycji i funkcje żył według dokumentacji sond. Nie sugeruj się samym kolorem.

| Złącze | VDD | DQ | GND |
|---|---|---|---|
| S0 · sterownik | W3.4 (+3,3 V) | U1 GPIO4 (D4) | W2.5 |
| S1 · lewa sonda, zasilanie | U4 VDD | U4 DQ | U4 GND |
| S2 · prawa sonda, powrót | U5 VDD | U5 DQ | U5 GND |

Połącz równolegle odpowiadające sobie styki S0, S1 i S2. Na skrzyżowaniach bez kropki zastosuj izolowane przewody. Wlutuj **jeden R1 4,7 kΩ między DQ i VDD** dla obu sond. Nie podłączaj tu wyjścia 5 V z HLK. W2.5 obsługuje obie sondy; bez rozgałęźnika potrzeba szóstego miejsca GND.

**Kontrola przed podłączeniem:** na samej płytce, z odpiętymi trzema wtykami, sprawdź ciągłość każdej linii między gniazdami. Między VDD i DQ powinno być około 4,7 kΩ, a między GND i każdą z tych linii brak przejścia. Po uruchomieniu przypisz adresy 1-Wire do zasilania i powrotu, ogrzewając kolejno każdą sondę. Sama zamiana wtyków nie zmienia adresów.

### Odbiorniki i kontrola

- Dla każdego używanego kanału: L za F2 → COM, NO → pin 1 zacisku siłownika, N → pin 2. Przykłady: J21 → K1 → J2.1 i J12 → J2.2; J28 → K8 → J9.1 i J19 → J9.2. NC wolny. W fazie 1 podłączone są 3–4 siłowniki.
- **K9 i J10 pozostają niepodłączone po stronie obciążenia**. Nie doprowadzaj fazy do U3. K10 NO/COM → J11.1/J11.2 → RT, bez sieci i bez połączenia z GND. Przed dodaniem pompy sprawdź separację jej obwodu od RT.
- Odłącz wszystkie źródła, także USB i kocioł. Sprawdź polaryzację wiązek, brak zwarć między szynami i oznaczenia COM/NO. Logikę i działanie LOW przetestuj z osobnego zasilacza 5 V z ograniczeniem prądowym, przy odpiętym HLK, odbiornikach i RT. Sprawdź oba czujniki i przypisanie kanałów.
- **Nie zasilaj otwartego prototypu z sieci.** Montaż i odbiór części 230 V zleć elektrykowi, w tym sprawdzenie zabezpieczeń, izolacji, osłon, PE i odciążenia kabli. D1 nie jest wskaźnikiem braku napięcia.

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

**230 V występuje także na stykach podłączonych przekaźników i zaciskach odbiorników.** Oddzielić je i ich okablowanie od ESP, 1-Wire oraz RT kotła. Wyjęcie F1 nie odłącza listwy L.

| Płytka | Elementy |
|---|---|
| AC (230 V) | J1, F1, F2, MOV, PS1 (HLK-10M05), C1, D1 + R2, złącze J30 (+5 V/GND), listwy L i N (J12–J29) |
| Sterownik i moduły przekaźników (również 230 V) | U1 (ESP32), U2, U3, C2, R1, U4, U5, zaciski 2-pin J2–J11 |

Połączenia między płytkami:

- Z J30 na płytce AC do ESP i przekaźników: pin 1 = `+5V`, pin 2 = `GND`.
- `L_OBC`: do 8 kabli z listwy L (J21–J28) na COM K1–K8; J29 na K9 tylko w przyszłym wariancie z pompą.
- Styki NO K1–K8 do pinu 1 zacisków J2–J9, przewody neutralne z J12–J19 do pinu 2. J20 i J29 to rezerwa dla pompy. **J29 pozostaje pod napięciem za F2** nawet bez podłączonej pompy.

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
- W wariancie z metalową płytą montażową połączyć ją z PE i użyć dystansów nylonowych pod płytkami logiki. PE odbiorników wymagających ochrony prowadzić osobno.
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
