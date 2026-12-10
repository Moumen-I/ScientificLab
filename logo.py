from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

def main():
    dossier = Path(__file__).resolve().parent

    image = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    dessin = ImageDraw.Draw(image)

    dessin.rounded_rectangle(
        (15, 15, 497, 497),
        radius=100,
        fill="#14263D",
        outline="#38BDF8",
        width=8
    )

    try:
        police = ImageFont.truetype(
            "/Library/Fonts/Arial Bold.ttf", 240
        )
    except OSError:
        police = ImageFont.truetype("DejaVuSans.ttf", 240)

    dessin.text(
        (256, 235),
        "SL",
        font=police,
        fill="#FFFFFF",
        anchor="mm"
    )

    dessin.rounded_rectangle(
        (115, 380, 397, 396),
        radius=8,
        fill="#38BDF8"
    )

    image.save(dossier / "logo.png")

    image.resize((128, 128)).save(
        dossier / "logo_small.png"
    )

    print("Logo ScientificLab cree avec succes !")


if __name__ == "__main__":
    main()
