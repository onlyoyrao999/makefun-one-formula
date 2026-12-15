"""One Formula, Same Face — reusable AI image formula."""

TEXT = (
    "LOCK: [Mara, 32, oval face, green eyes, nose freckles, scar through "
    "left brow, black bob, blunt fringe] — same face always, no "
    "age/gender/ethnicity drift. STYLE: [soft 3D clay render, matte skin, "
    "teal+amber only]. LIGHT: [warm key camera-left, cool rim, soft "
    "shadows, fixed direction]. TEMPLATE: 'Portrait of [LOCK], [ACTION], "
    "[WARDROBE], in [SETTING], [STYLE], [LIGHT], head-and-shoulders, 85mm, "
    "eyes to camera, no extra people/text.' SCENES: 1) laughing, rainy "
    "neon alley, yellow raincoat; 2) focused, dawn bakery, flour on cheek; "
    "3) windswept, lighthouse steps, red scarf. Keep seed/character ref + "
    "face weight high; swap only action/setting/wardrobe. CHECK: scar + "
    "freckles present? eyes/fringe unchanged? light left-warm/right-cool? "
    "palette teal-amber, no purple/pink creep? skin matte, no plastic "
    "shine? Any fail: regenerate, stronger lock — never accept a 'close "
    "enough' cousin. NEGATIVE: different person, new hairstyle, watermark."
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
