# HLK-10M05 — osobny zasilacz 230 V AC → 5 V DC, rewizja A

[Projekt KiCad](hlk-10m05.kicad_pro) · [Schemat PDF](hlk-10m05.pdf) · [Przymiarka A4 w skali 1:1](hlk-10m05-1to1.pdf)

To wariant **tylko dla zasilacza**, a nie cała płytka AC ze [schematu sterownika](../../README-schemat.pl.md). Nie ma tu F2, listew J12–J29, przekaźników ani ESP. Nie zasilać siłowników ani pompy z toru F1. J30 to osobny zacisk wyjściowy DC. Obciążalność modułu to 2 A **łącznie** z diodą D1, z uwzględnieniem ograniczeń temperaturowych producenta.

**Prototyp do weryfikacji, nie projekt dopuszczony do pracy z siecią.** Przed produkcją i uruchomieniem osoba z odpowiednimi kwalifikacjami powinna sprawdzić projekt oraz montaż, w tym izolację, warunki środowiskowe, dobór i zdolność wyłączania F1, zabezpieczenie termiczne MOV, osłony, odciążenie przewodów i ochronę przeciwporażeniową obudowy. ERC/DRC nie zastępują tych sprawdzeń ani testów elektrycznych. Nie podłączać otwartej płytki do sieci.

## Polaryzacja i montaż

Patrz od strony elementów, z wejściem J1 po lewej:

- **J1:** góra 1 = L, dół 2 = N. F1 jest w torze L. RV1 jest równolegle do wejścia PS1, **za** F1.
- **PS1:** po lewej 1 = AC/L i 2 = AC/N; po prawej **góra 3 = −Vo (GND), dół 4 = +Vo (+5 V)**. To numeracja z [rysunku Hi-Link, ostatnia strona, TOP](https://agelectronica.lat/pdfs/textos/H/HLK-10M05.PDF). Symbol `floor-heat:HLK_10M05` w projekcie całego sterownika ma odwrotną numerację wyjść. Nie przenosić go na tę PCB.
- **J30:** góra 2 = GND, dół 1 = +5 V. Nie mostkować GND z N ani PE. Nie podawać równolegle zasilania z USB.
- **D1:** pole kwadratowe 1 = katoda (K, GND), 2 = anoda (A, przez R2 do +5 V). Tutaj użyto `Device:LED`, nie symbolu z projektu sterownika. C3: plus w dół, pasek minusa w górę. C1 jest niepolarny.

Wydrukuj przymiarkę **bez dopasowania do strony**. Sprawdź linijką szerokość 110 mm, a następnie przyłóż rzeczywiste elementy. W szczególności sprawdź opis na module, rozstaw nóg PS1, zaciski, oprawkę i wyprowadzenia warystora. Nie zakładaj zgodności wersji `-ZJ` ani modułu o innym rastrze.

## Części na jedną PCB

| Oznaczenie | Element | Wymiary / wykonanie |
|---|---|---|
| J1 | [METZ CONNECT 31171102 / RT13702HBWC](https://media.metz-connect.com/files/171/Data_sheet_311711.PDF), 2P | 7,50 mm, wejście przewodów z lewej; nie 5,08 mm ani 7,62 mm |
| F1 | [Bulgin FX0456](https://www.bulgin.com/products/pub/media/bulgin/data/Fuseholders.pdf), zamknięta oprawka pionowa + wkładka T1A 250 V AC | 5 × 20 mm, styki co 10 mm, cztery kołki ustalające; sprawdzić wysokość pod pokrywą |
| RV1 | [Bourns MOV-10D561K](https://www.bourns.com/docs/product-datasheets/mov10d.pdf), proste nóżki | Rozstaw 7,5 mm, przesunięcie 3,8 mm; nie jest to 14D471K z ogólnego BOM |
| PS1 | [Hi-Link HLK-10M05](https://www.hlktech.net/index.php?id=134) | 42,5 mm między rzędami; 7,8 mm po stronie AC i 22,6 mm po stronie DC, otwory Ø1,3 mm |
| C1 | Ceramiczny osiowy 100 nF / 50 V | 10 mm, korpus do 5,1 × Ø3,1 mm, wyłącznie po stronie DC |
| C3 | Elektrolityczny 220 µF / 25 V | Ø10 mm, rozstaw 5 mm; dodatkowa filtracja wyjścia. C2 w sterowniku pozostaje przy ESP |
| R2, D1 | 1 kΩ / 0,25 W i czerwona LED Ø3 mm | R2 osiowy 10,16 mm, D1 2,54 mm; wskaźnik napięcia, nie pomiar jego wartości |
| J30 | Phoenix Contact MKDS 1,5/2-5,08, 2P | 5,08 mm, wyjście przewodów w prawo |

Wartości F1 i RV1 przyjęto według tabel w [karcie Hi-Link V2.0, rozdz. 5 i 8](https://manuals.plus/m/ed15d335b4c8a62cc636578c5012878cceebac918034cf12f70a3d9dac4b3176.pdf). Starsze wydania różnią się m.in. zaleceniem dla bezpiecznika. Sprawdź wydanie właściwe dla posiadanego modułu. Wariant podstawowy nie zawiera filtra EMC z kondensatorem X2 i dławikiem wspólnym z aplikacji producenta. Nie zakładać zgodności EMC bez weryfikacji kompletnego urządzenia.

## Płytka i kontrola zmian

- FR-4 1,6 mm, dwie warstwy, założona miedź 35 µm. Obrys 110 × 60 mm, cztery otwory nieplaterowane Ø3,2 mm na dystanse M3, po 5 mm od krawędzi (rozstaw 100 × 50 mm).
- Ścieżki AC 1,2 mm, główne DC 2 mm, gałąź wskaźnika 0,5 mm. Pas 22 mm pod PS1 wyklucza miedź na obu warstwach. [Reguły projektu](hlk-10m05.kicad_dru) kontrolują 4 mm pomiędzy różnymi sieciami AC oraz 10 mm odstępu w powietrzu i po powierzchni pomiędzy AC a DC. To założenia projektowe, nie potwierdzenie spełnienia norm.
- Otwórz `.kicad_pro` razem z `.kicad_dru`, `fp-lib-table` i `HLK_Supply.pretty/` (lokalne obudowy F1 i RV1). Pozostałe elementy pochodzą ze standardowych bibliotek KiCad 7.0.11. Sprawdzono w KiCad 10.0.9; przy nowszych bibliotekach porównaj wymiary przed aktualizacją obudów.

Kontrola i ponowny eksport z katalogu projektu:

```sh
kicad-cli sch erc --exit-code-violations -o /tmp/hlk-erc.rpt hlk-10m05.kicad_sch
kicad-cli pcb drc --schematic-parity --all-track-errors --exit-code-violations -o /tmp/hlk-drc.rpt hlk-10m05.kicad_pcb
kicad-cli sch export pdf -o hlk-10m05.pdf hlk-10m05.kicad_sch
kicad-cli pcb export pdf --mode-single --layers F.Silkscreen,F.Mask,Edge.Cuts,User.Drawings --scale 1 --black-and-white -o hlk-10m05-1to1.pdf hlk-10m05.kicad_pcb
```
