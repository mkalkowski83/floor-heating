# HLK-10M05 — zasilacz 5 V i listwy śrubowe L/N, rewizja D

**Polski** · [English](README.en.md)

[Projekt KiCad](hlk-10m05.kicad_pro) · [Schemat PDF](hlk-10m05.pdf) · [Przymiarka A4 w skali 1:1](hlk-10m05-1to1.pdf)

Płytka AC ze [schematu sterownika](../../README-schemat.pl.md). Z J1 faza rozchodzi się na dwa niezależnie zabezpieczone tory: **F1 → HLK → J30 (5 V DC)** oraz **F2 → J21 (230 V AC)**. J12 rozdziela neutralny z J1. ESP, moduły przekaźników i zaciski odbiorników J2–J11 pozostają poza tą PCB. Obciążalność HLK to 2 A łącznie z diodą D1, z uwzględnieniem ograniczeń temperaturowych producenta.

**Prototyp do weryfikacji, nie projekt dopuszczony do pracy z siecią.** Przed produkcją i uruchomieniem osoba z odpowiednimi kwalifikacjami powinna sprawdzić projekt oraz montaż, w tym izolację, warunki środowiskowe, dobór i zdolność wyłączania F1 i F2, zabezpieczenie termiczne MOV, osłony, odciążenie przewodów i ochronę przeciwporażeniową obudowy. ERC/DRC nie zastępują tych sprawdzeń ani testów elektrycznych. Nie podłączać otwartej płytki do sieci.

## Parametry produkcyjne PCB — rewizja D

| Parametr | Wartość |
|---|---|
| Zakres | Wykonanie PCB bez montażu elementów |
| Wymiary po frezowaniu | 130 × 90 mm |
| Laminat | FR-4, grubość nominalna 1,6 mm |
| Miedź | 2 warstwy, końcowa grubość po metalizacji 35 µm na każdej stronie |
| Soldermaska i opis | Zielona maska po obu stronach, biały opis tylko od strony elementów |
| Pokrycie padów | HASL bezołowiowy |
| Otwory metalizowane (PTH) | 40, w tym 4 × Ø1,5 mm dla F1 i F2 |
| Otwory niemetalizowane (NPTH) | 4 × Ø3,2 mm pod mocowania M3 |
| Obróbka mechaniczna | Frezowanie po obrysie z pliku `.gm1`, bez rylcowania |
| Panelizacja | Pojedyncza płytka bez panelizacji i marginesów technologicznych |

Liczbę płytek i termin realizacji ustal osobno dla każdego zamówienia.

### Pliki produkcyjne

Wszystkie warianty zawierają te same pliki Gerber X2: miedź i soldermaskę po obu stronach, górny nadruk oraz obrys. Wybierz jeden zestaw zależnie od wymaganych formatów:

- [Gerbery i wiercenia (ZIP)](fabrication/hlk-10m05-D-gerber-drill.zip) — dwa pliki Excellon w mm, osobno dla PTH i NPTH.
- [Gerbery, wiercenia i źródło KiCad (ZIP)](fabrication/hlk-10m05-D-gerber-drill-kicad.zip) — ten sam zestaw z dodatkowym plikiem `.kicad_pcb`.
- [Same Gerbery (ZIP)](fabrication/hlk-10m05-D-gerber.zip) oraz [osobny plik wierceń (DRL)](fabrication/hlk-10m05-D.drl) — jeden plik Excellon w mm zawierający zarówno PTH, jak i NPTH.

Używaj razem wyłącznie plików rewizji D. W podglądzie sprawdź nadruk `REV D`, raster J30 **2,50 mm** (w rewizji C: 5,08 mm), po dwa otwory na każdą oprawkę i cztery niemetalizowane otwory M3. Po zmianie PCB wygeneruj wszystkie warianty ponownie.

## Listwy obciążeń 230 V

Każda listwa ma dziewięć śrub połączonych na PCB jedną ścieżką. Nie potrzeba mostków zewnętrznych. Numeracja pojedynczych pól ze schematu sterownika odpowiada pinom dwóch złączy na tej PCB:

| Listwa PCB | Pola na schemacie sterownika | Połączenie poza PCB |
|---|---|---|
| J21, piny 1–8 (`L_OBC`) | J21–J28 | COM K1–K8; z NO każdego kanału na pin 1 odpowiedniego J2–J9 |
| J12, piny 1–8 (`N`) | J12–J19 (`N_OBC`) | Pin 2 odpowiedniego J2–J9, neutralny siłowników Z1–Z8 |
| J21.9 i J12.9 | J29 i J20 | Rezerwa pompy: COM K9 i N dla J10.2; NO K9 do J10.1 |

Od strony elementów, przy J1 z lewej, górna listwa L ma oznaczenia **K9 → K1** od lewej, dolna N **Z1 → Z8, P**. Wejścia przewodów są skierowane na zewnątrz. Rezerwa nie oznacza braku napięcia: **J21 ma stałą fazę za F2**, także przy wyłączonych przekaźnikach lub przepalonym F1. Podłączenie siłownika bezpośrednio między szyny ominęłoby przekaźnik. Nie łączyć szyn z VCC, JD-VCC, GPIO ani suchym stykiem K10/RT.

F2 jest wspólny dla wszystkich kanałów, nie po 2 A na kanał. Przed użyciem rezerwy sprawdzić łączne obciążenie, prąd rozruchu, parametry styków i separację K9 od RT. Na PCB nie ma szyny PE; przewód ochronny odbiornika wymagającego PE prowadzi się osobno, nigdy przez N, GND ani przekaźnik. Zgaszona D1 nie oznacza braku 230 V.

## Polaryzacja i montaż

Patrz od strony elementów, z wejściem J1 po lewej:

- **J1:** góra 1 = L, dół 2 = N. F1 jest w torze L. RV1 jest równolegle do wejścia PS1, **za** F1.
- **F2 u góry (T2A), F1 poniżej (T1A).** Oprawki leżą poziomo. Ich osie są oddalone o 12 mm, co daje nominalnie 3 mm między osłonami. Przymierz obie osłony i sprawdź dostęp przy zamontowanych przewodach. Otwarta oprawka PTF/15 ma stopień ochrony IP00. Osłona nie zastępuje obudowy. Przed wymianą wkładki odłącz zasilanie całego urządzenia i potwierdź brak napięcia.
- **PS1:** po lewej 1 = AC/L i 2 = AC/N; po prawej **góra 3 = −Vo (GND), dół 4 = +Vo (+5 V)**. To numeracja z [rysunku Hi-Link, ostatnia strona, TOP](https://agelectronica.lat/pdfs/textos/H/HLK-10M05.PDF). Symbol `floor-heat:HLK_10M05` w projekcie całego sterownika ma odwrotną numerację wyjść. Nie przenosić go na tę PCB.
- **J30:** góra 2 = GND (czarny), dół 1 = +5 V (czerwony). Wtyczkę wsuwa się prostopadle do PCB. Zostaw nad nią miejsce na przewody i wypięcie. Przed podłączeniem sprawdź miernikiem polaryzację odłączonej wiązki, także gotowej. Nie mostkować GND z N ani PE. Nie podawać równolegle zasilania z USB.
- **D1:** pole kwadratowe 1 = katoda (K, GND), 2 = anoda (A, przez R2 do +5 V). Tutaj użyto `Device:LED`, nie symbolu z projektu sterownika. C3: plus w dół, pasek minusa w górę. C1 jest niepolarny.

Wydrukuj przymiarkę **bez dopasowania do strony**. Sprawdź linijką szerokość 130 mm, a następnie przyłóż rzeczywiste elementy. W szczególności sprawdź opis na module, rozstaw nóg PS1, zaciski, oprawki i wyprowadzenia warystora. Nie zakładaj zgodności wersji `-ZJ` ani modułu o innym rastrze.

## Części na jedną PCB

| Oznaczenie | Element | Wymiary / wykonanie |
|---|---|---|
| J1 | [METZ CONNECT 31171102 / RT13702HBWC](https://media.metz-connect.com/files/171/Data_sheet_311711.PDF), 2P | 7,50 mm, wejście przewodów z lewej; nie 5,08 mm ani 7,62 mm |
| F1, F2 | 2 × [PTF/15](https://www.stelvio-kontek.com/download/wesk_catalogo_ptf_singole_bassa.pdf#page=12) i 2 × [osłona BS140](https://www.stelvio-kontek.com/download/wesk_catalogo_ptf_singole_bassa.pdf#page=36); wkładki 5 × 20 mm, F1 T1A i F2 T2A, obie 250 V AC | Dwie proste nóżki, raster 22,6 mm, otwory Ø1,5 mm. Obrys z osłoną 26,6 × 9 mm |
| J12, J21 | 2 × [Phoenix Contact MKDS 1,5/9-5,08, nr 1715815](https://www.phoenixcontact.com/pl-pl/produkty/zacisk-plytki-drukowanej-nie-wtykowy-mkds-15-9-508-1715815), śrubowe 9P | Raster 5,08 mm (nie 5,00 mm), otwory Ø1,3 mm; sprawdzić przekrój z tulejką |
| RV1 | [Bourns MOV-10D561K](https://www.bourns.com/docs/product-datasheets/mov10d.pdf), proste nóżki | Rozstaw 7,5 mm, przesunięcie 3,8 mm; nie jest to 14D471K z ogólnego BOM |
| PS1 | [Hi-Link HLK-10M05](https://www.hlktech.net/index.php?id=134) | 42,5 mm między rzędami; 7,8 mm po stronie AC i 22,6 mm po stronie DC, otwory Ø1,3 mm |
| C1 | Ceramiczny osiowy 100 nF / 50 V | 10 mm, korpus do 5,1 × Ø3,1 mm, wyłącznie po stronie DC |
| C3 | Elektrolityczny 220 µF / 25 V | Ø10 mm, rozstaw 5 mm; dodatkowa filtracja wyjścia. C2 w sterowniku pozostaje przy ESP |
| R2, D1 | 1 kΩ / 0,25 W i czerwona LED Ø3 mm | R2 osiowy 10,16 mm, D1 2,54 mm; wskaźnik napięcia, nie pomiar jego wartości |
| J30 | [JST-XH B2B-XH-A](https://www.jst-mfg.com/product/pdf/eng/eXH.pdf), 2P | Pionowe THT bez kołka, raster 2,50 mm, dwa otwory Ø1,0 mm, szerokość 7,4 mm |
| Wiązka J30 | 1 × XHP-2, 2 × SXH-001T-P0.6N | Linka AWG22 (0,33 mm²), średnica izolacji 1,3–1,9 mm. Złącze JST: 3 A z AWG22; limit zasilacza pozostaje 2 A łącznie z D1 |

Wartości F1 i RV1 przyjęto według tabel w [karcie Hi-Link V2.0, rozdz. 5 i 8](https://manuals.plus/m/ed15d335b4c8a62cc636578c5012878cceebac918034cf12f70a3d9dac4b3176.pdf). Starsze wydania różnią się m.in. zaleceniem dla bezpiecznika. Sprawdź wydanie właściwe dla posiadanego modułu. Wariant podstawowy nie zawiera filtra EMC z kondensatorem X2 i dławikiem wspólnym z aplikacji producenta. Nie zakładać zgodności EMC bez weryfikacji kompletnego urządzenia.

## Płytka i kontrola zmian

- FR-4 1,6 mm, dwie warstwy, założona miedź 35 µm. Obrys 130 × 90 mm, cztery otwory nieplaterowane Ø3,2 mm na dystanse M3, po 5 mm od krawędzi (rozstaw 120 × 80 mm). Zostawić miejsce na przewody po wszystkich czterech stronach.
- Szyny L/N i doprowadzenia obciążeń 2 mm, gałąź AC zasilacza 1,2 mm, główne DC 2 mm, gałąź wskaźnika 0,5 mm. Pas 22 mm pod PS1 wyklucza miedź na obu warstwach. [Reguły projektu](hlk-10m05.kicad_dru) kontrolują odstępy w powietrzu i po powierzchni: 4 mm pomiędzy różnymi sieciami AC oraz 10 mm pomiędzy AC a DC. To założenia projektowe, nie potwierdzenie spełnienia norm.
- Otwórz `.kicad_pro` razem z `.kicad_dru`, `fp-lib-table` i `HLK_Supply.pretty/` (lokalne obudowy F1, F2 i RV1). Pozostałe elementy pochodzą ze standardowych bibliotek KiCad 7.0.11. Sprawdzono w KiCad 10.0.9; przy nowszych bibliotekach porównaj wymiary przed aktualizacją obudów.

Kontrola i ponowny eksport z katalogu projektu:

```sh
kicad-cli sch erc --exit-code-violations -o /tmp/hlk-erc.rpt hlk-10m05.kicad_sch
kicad-cli pcb drc --schematic-parity --all-track-errors --exit-code-violations -o /tmp/hlk-drc.rpt hlk-10m05.kicad_pcb
kicad-cli sch export pdf -o hlk-10m05.pdf hlk-10m05.kicad_sch
kicad-cli pcb export pdf --mode-single --layers F.Silkscreen,F.Mask,Edge.Cuts,User.Drawings --scale 1 --black-and-white -o hlk-10m05-1to1.pdf hlk-10m05.kicad_pcb
```

Angielskie PDF-y obu projektów odtworzysz poleceniem `python3 ../export_english.py`. Skrypt tłumaczy opisy na kopiach tymczasowych i nie zmienia oznaczeń na fizycznej płytce.
