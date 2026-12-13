import os

def get_line():
    # Formula locks lighting, background, angle, lens and style as
    # slots with defaults; example uses one true bank detail only:
    # the smallest sister is 3.5 jin, so her coat is the size proof.
    return (
        "FORMULA: Studio photo of [PRODUCT: name + material + colour] "
        "centred on [BACKGROUND: seamless warm-white], lit by "
        "[LIGHTING: one softbox 45 degrees left, white bounce right], "
        "camera [ANGLE: 30 degrees above, straight-on], "
        "[LENS: 85mm, f/8], [STYLE: clean e-commerce, true colour, "
        "sharp surface detail, soft contact shadow], one "
        "[SCALE PROP] beside it, no text, "
        "no hands, square crop.\n"
        "EXAMPLE: Studio photo of a cream knitted dog coat sized for "
        "a 3.5-jin Maltese, centred on seamless warm-white, one softbox "
        "45 degrees left, white bounce right, camera 30 degrees above "
        "straight-on, 85mm f/8, clean e-commerce, true colour, sharp "
        "stitching detail, soft contact shadow, a 30cm ruler beside "
        "it, no text, no hands, "
        "square crop."
    )

def main():
    o = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(o, exist_ok=True)
    with open(o + '/entry.txt', 'w') as fh:
        fh.write(get_line())

if __name__ == '__main__':
    main()
