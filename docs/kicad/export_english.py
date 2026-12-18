"""Export English PDFs from temporary copies of the shared KiCad drawings."""

import re
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parent
HLK = ROOT / "hlk-10m05"
CONTROLLER = ROOT / "floor-heating-manifold"

CONTROLLER_TEXT = {
    "Ogrzewanie podłogowe — moduł góra": "Underfloor heating — upstairs module",
    "PLYTKA AC 230 V: HLK, F1, F2, J1, listwy L/N": "230 V AC BOARD: HLK, F1, F2, J1, L/N blocks",
    "PLYTKA AC: listwy L/N": "AC BOARD: neutral J12–J20, live J21–J29",
    "PLYTKA LOGIKI: ESP, przekazniki, 1-Wire":
        "CONTROL BOARD: ESP, relays, 1-Wire. K1–K9 contacts and J2–J10 carry 230 V.",
    "2x 5V, zworka zdjeta": "2x 5V, jumper off",
    "8x 5V, zworka zdjeta": "8x 5V, jumper off",
    "zasilanie": "flow",
    "powrot": "return",
    "POMPA": "PUMP",
    "do POMPA": "to PUMP",
    **{f"do ZAW{i}": f"to ZAW{i}" for i in range(1, 9)},
}

HLK_TEXT = {
    "HLK-10M05  |  Zasilacz i rozdział 230 V AC": "HLK-10M05  |  Supply and 230 V AC distribution",
    "Prototyp do weryfikacji • 9 × L / 9 × N": "Prototype for review • 9 × L / 9 × N",
    "01   /   WEJŚCIE  230 V AC": "01   /   230 V AC INPUT",
    "02   /   WYJŚCIE  5 V DC": "02   /   5 V DC OUTPUT",
    "J1    1 = L, 2 = N   •   F1 tylko dla HLK   •   RV1 za F1":
        "J1    1 = L, 2 = N   •   F1: HLK only   •   RV1 after F1",
    "J30    1 = +5 V, 2 = GND   •   2 A łącznie z D1":
        "J30    1 = +5 V, 2 = GND   •   2 A including D1",
    "03   /   LISTWY  230 V AC": "03   /   230 V AC TERMINALS",
    "N   /   neutralny do odbiorników": "N   /   neutral to loads",
    "1–8: ZAW1–8   •   9: pompa": "1–8: valves 1–8   •   9: pump",
    "L   /   faza na COM przekaźników": "L   /   live to relay COM",
    "04   /   POŁĄCZENIA": "04   /   CONNECTIONS",
    "J12   /   N z J1: piny 1–9 na zaciski neutralne J2–J10 (pin 2).":
        "J12   /   N from J1: pins 1–9 to neutral on J2–J10 (pin 2).",
    "J21   /   L po F2: piny 1–9 na COM K1–K9. Stała faza, nie wyjścia NO.":
        "J21   /   L after F2: pins 1–9 to K1–K9 COM. Unswitched live, not NO.",
    "NO K1–K9 na J2–J10 (pin 1). Kanał 9 rezerwowy. K10 / RT bez 230 V.":
        "K1–K9 NO to J2–J10 (pin 1). Channel 9 spare. No 230 V on K10 / RT.",
    "PS1   /   od góry, AC po lewej: 3 = −Vo, 4 = +Vo. Sprawdź nadruk.":
        "PS1   /   top view, AC left: 3 = −Vo, 4 = +Vo. Check markings.",
    "D1: 1 = katoda (GND), 2 = anoda. Nie łączyć GND z N ani PE.":
        "D1: 1 = cathode (GND), 2 = anode. Keep GND separate from N and PE.",
    "UWAGA   /   Napięcie sieciowe": "WARNING   /   Mains voltage",
    "Wymaga zamkniętej obudowy i oceny izolacji, zabezpieczeń i EMC.":
        "Use a closed enclosure. Review insulation, protection and EMC.",
    "Wyjęcie F1 nie odłącza obciążeń. F2 nie odłącza zasilacza.":
        "F1 does not isolate the loads. F2 does not isolate the supply.",
}

# Translate only the drawing notes. The silkscreen must match the physical PCB.
FIT_TEXT = {
    "HLK-10M05   /   C      •      PRZYMIARKA  1:1": "HLK-10M05   /   C      •      FIT CHECK  1:1",
    "Druk A4 w skali 100%   |   widok od strony elementów": "Print A4 at 100%   |   component side",
    "4 × M3   /   otwory Ø3,2 mm   /   rozstaw 120 × 80 mm":
        "4 × M3   /   Ø3.2 mm holes   /   120 × 80 mm spacing",
    "Sprawdź szerokość wydruku (130 mm) i rozstaw nóżek przed zamówieniem.":
        "Check print width (130 mm) and pin spacing before ordering.",
    "Prototyp 230 V   •   nie jest dokumentacją produkcyjną.":
        "230 V prototype   •   not a fabrication drawing.",
}


def export(source, translations, output, *options):
    text = source.read_text(encoding="utf-8")
    if source.parent == CONTROLLER:
        # The original A3 notes overlap relay pins or extend past the frame.
        # Group them in the blank area below the circuit in the PDF copy only.
        for y, note in zip((250, 260, 270), (s for s in translations if s.startswith("PLYTKA "))):
            pattern = rf'(\(text "{re.escape(note)}"\s+\(exclude_from_sim no\)\s+)\(at [^)]+\)'
            text, count = re.subn(pattern, rf'\g<1>(at 30 {y} 0)', text)
            if count != 1:
                raise ValueError(f"Check A3 note placement: {note}")

    for original, translated in translations.items():
        if f'"{original}"' not in text:
            raise ValueError(f"Update translation for {source.name}: {original}")
        text = text.replace(f'"{original}"', f'"{translated}"')

    with TemporaryDirectory() as folder:
        copy = Path(folder) / source.name
        copy.write_text(text, encoding="utf-8")
        kind = "pcb" if source.suffix == ".kicad_pcb" else "sch"
        run(["kicad-cli", kind, "export", "pdf", *options, "-o", output, copy], check=True)


if __name__ == "__main__":
    export(CONTROLLER / "floor-heating-manifold.kicad_sch", CONTROLLER_TEXT,
           ROOT.parent / "floor-heating-manifold.en.pdf", "--exclude-pdf-property-popups")
    export(HLK / "hlk-10m05.kicad_sch", HLK_TEXT, HLK / "hlk-10m05.en.pdf",
           "--exclude-pdf-property-popups")
    export(HLK / "hlk-10m05.kicad_pcb", FIT_TEXT, HLK / "hlk-10m05-1to1.en.pdf",
           "--mode-single", "--layers", "F.Silkscreen,F.Mask,Edge.Cuts,User.Drawings",
           "--scale", "1", "--black-and-white")
