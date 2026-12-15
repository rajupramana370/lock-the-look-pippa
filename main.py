"""Lock the Character, Lock the Look — reusable AI-video formula entry.

Writes one dense, beginner-runnable formula (1-1000 chars) to
/output/entry.txt, falling back to ./output/entry.txt, then verifies
the file byte-for-byte against the formula before printing it.
"""

from pathlib import Path

FORMULA = (
    "LOCK THE LOOK: Pippa, lighthouse girl (original).\n"
    "1 SHEET front/side/3-4+smile/fear/wonder.Anchors:round face,teal eyes,"
    "copper bob #B5522A,freckles,mustard coat #E8A81C,teal scarf #17808A,"
    "cream boots,brass key,head:body 1:3.\n"
    "2 VERBATIM:[CHAR Pippa round-face teal-eyes copper-bob freckles mustard-coat "
    "teal-scarf cream-boots brass-key 1:3][ACTION verb+feel][CAMERA MS 35mm push-in]"
    "[LIGHT dawn][STYLE 3D clay][NEG morph 6-fingers text outfit-change]\n"
    "3 CONTINUITY seed 4217;sheet=ref image,LoRA/adapter .8 if any;"
    "same wardrobe/props/bg;1 change/shot;last→first frame/match-cut.\n"
    "4 SOUND 1 voice preset/clone:girl +2st,2.4 words/s,soft accent,calm-wonder."
    "Audio first,lip-sync to it,check p/b/m plosives;sea amb. -24dB,piano,"
    "SFX on action.\n"
    "5 FINISH upscale 1080x1920,interp. 24fps;QC:reject missing scarf/key;"
    "flicker/drift/artifact→regenerate,never patch;export H.264 1080x1920 24fps 12Mbps.\n"
    "6 FIX face→↑ref+repaste CHAR;outfit→lock seed/sheet,simplify;voice→same preset;"
    "flicker→less motion+interpolate."
)


def write_entry(text: str) -> Path:
    """Write to /output/entry.txt, else ./output/entry.txt; return the path."""
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    assert FORMULA.strip(), "formula must not be whitespace-only"
    assert 1 <= len(FORMULA) <= 1000, f"formula is {len(FORMULA)} chars, limit 1000"
    path = write_entry(FORMULA)
    written = path.read_bytes()
    assert written == FORMULA.encode("utf-8"), "entry.txt differs from formula"
    print(FORMULA)
    print(f"\n[{len(FORMULA)} characters -> {path}]")


if __name__ == "__main__":
    main()
