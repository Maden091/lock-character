FORMULA = """LOCK THE LOOK (hero: Milo)
1 ANCHOR: front/side/back/3-4 + 6 expressions, plain bg, flat light. Freeze round face, copper fringe, teal hoodie, mustard scarf, 4-head body, #0E7C7B/#F2B134; sheet = reference image every shot, never redesign.
2 SHOT: "[anchor]+[one action]+[size/angle]+[place/time]+[light]+[flat 2D outline]". Negative: "extra fingers, new outfit, changed hair, morphing face".
3 CONTINUITY: same seed, ref weight 0.8, LoRA/adapter 0.7 if supported; wardrobe/props/bg fixed per scene; cut on action, hold eyeline/screen direction; first/last-frame refs join cuts.
4 SOUND: one voice (bright boy, slight lisp, calm pace); dialogue first, max 12 chars/sec, lip-sync to visemes, room tone under cuts, music -18dB under speech, SFX on contact.
5 QC: reject drift/flicker/extra limbs; deflicker, interpolate 24fps, upscale 2x last; 1080x1920 H.264, -14 LUFS.
FIX drift: ref weight up, motion down; flicker: lock seed/denoise; lips: shorten+re-time; style: restore palette+negative."""


def main():
    assert len(FORMULA) + 1 <= 1000, "formula exceeds the 1000-character cap"
    for anchor in ("ANCHOR", "SHOT", "CONTINUITY", "SOUND", "QC", "FIX"):
        assert anchor in FORMULA, anchor
    print(FORMULA)


if __name__ == "__main__":
    main()
