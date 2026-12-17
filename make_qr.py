"""Erzeugt lokal einen QR-Code (PNG) für einen Link. Nichts wird ins Internet geschickt.

Benutzung:  python make_qr.py https://DEIN-NUTZERNAME.github.io/gartenflitzer/
Voraussetzung: pip install "qrcode[pil]"
"""
import sys

import qrcode


def main() -> None:
    if len(sys.argv) < 2:
        print("Bitte den Link angeben, z. B.: python make_qr.py https://name.github.io/gartenflitzer/")
        sys.exit(1)
    url = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else "gartenflitzer-qr.png"
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=12, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    qr.make_image(fill_color="black", back_color="white").save(out)
    print(f"QR-Code gespeichert: {out}")


if __name__ == "__main__":
    main()
