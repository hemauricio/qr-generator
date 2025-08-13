from qrcode import QRCode, constants
from PIL import Image
import json

def create_qr():

    config = load_configuration()

    data = config.get("data")
    logo_path = config.get("logo_path")

    # Crea el objeto QR code
    qr = QRCode(
        version=1,
        error_correction= constants.ERROR_CORRECT_H,
        box_size=40,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    qr_img = qr.make_image(fill_color="black", back_color="white").convert('RGB')

    # Open logo if exists
    if logo_path:
        try:
            logo_img = Image.open(logo_path).convert('RGB')
        except FileNotFoundError:
            exit(f"Error: No logo file found at: {logo_path}")

        logo_size = int(qr_img.size[0] // 4)  # 25% size of QR

        # Resize
        logo_img = logo_img.resize((logo_size, logo_size))

        # Centering logo
        pos = ((qr_img.size[0] - logo_size) // 2, (qr_img.size[1] - logo_size) // 2)

        # Pasting logo in QR
        qr_img.paste(logo_img, pos)

    # Save image
    qr_img.save(config.get("dest_name"))

    print(f"QR code saved as {config.get("dest_name")}")

def load_configuration():

    config_file = "config.json"

    with open(config_file) as json_data:
        config = json.load(json_data)

    if not config.get("data"):
        exit("No data found in config.json file")
    if not config.get("dest_name"):
        exit("No destination name found in config.json file")

    return config
