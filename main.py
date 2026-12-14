import os

TEXT = (
    "MARA LOCK: paste every shot. 1 SHEET: turnaround, 6 expressions, 4 poses; "
    "pick hero. Anchors fixed: Mara 9, round face, gap-tooth, black bob, red clip LEFT, "
    "mustard overalls, teal tee, sneakers, 3.5-head proportions, #E8A317/#0F766E/#C1272D. "
    "Sheet expressions/poses only. "
    "2 PROMPT: anchors+[action]+[set]+'35mm eye-level, window light, flat 2D "
    "--neg morph, extra fingers, hair/outfit change, text'. Vary only action/set/camera. "
    "3 CONTINUITY: same seed, hero ref .8; LoRA/adapter from 20 sheet crops if avail.; "
    "wardrobe/props/bg frozen; shot N end-frame seeds N+1; cut on action, match eyeline/direction. "
    "4 VOICE: one TTS/clone (bright girl, slight lisp), fixed pitch/speed; dialogue first "
    "at 2.5 words/sec, lip-sync, .3s breaths; tone -30dB, music ducked -18dB, SFX on contact. "
    "5 QC: reject on clip/color/tooth change; deflicker, inpaint hands/face, 2x upscale, "
    "24fps interpolation, 1080x1920 H.264 CRF18, -14 LUFS. Fixes: drift=raise ref/lower motion; "
    "flicker=same seed; lips=re-time to waveform."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
