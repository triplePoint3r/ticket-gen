
import os
import uuid
import time

import pandas as pd
import qrcode
from PIL import Image, ImageDraw, ImageFont


# =========================
# Configuration
# =========================

# Create the output directory if it does not already exist.
OUTPUT_DIR = "tickets"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Input files.
IMAGE_PATH = "ticket.png"
CSV_PATH = "names.csv"
FONT_PATH = r"C:\Windows\Fonts\arial.ttf"

# Name area: the central cream-colored rectangle.
BOX_LEFT = 580
BOX_TOP = 380
BOX_RIGHT = 1280
BOX_BOTTOM = 460

# Text styling.
TEXT_COLOR = "#071827"
MAX_FONT_SIZE = 60
MIN_FONT_SIZE = 25
FONT_STEP = 2

# QR code: the detachable cream stub on the right.
QR_SIZE = 180
QR_X = 1480
QR_Y = 250

# Pause between generating tickets, in seconds.
DELAY = 1


def generate_qr_code(img):
    """Generate a unique QR code and paste it onto the ticket image."""

    # Generate a unique hexadecimal ticket identifier.
    ticket_id = uuid.uuid4().hex

    # Configure the QR code with high error correction.
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=2,
    )

    # Add the ticket identifier and automatically adjust the QR size.
    qr.add_data(ticket_id)
    qr.make(fit=True)

    # Create a black-and-white QR image.
    qr_img = qr.make_image(
        fill_color="black",
        back_color="white",
    ).convert("RGB")

    # Resize the QR code to fit the designated area.
    qr_img = qr_img.resize((QR_SIZE, QR_SIZE))

    # Paste the QR code onto the ticket template.
    img.paste(qr_img, (QR_X, QR_Y))

    # Return the identifier so it can be stored or printed.
    return ticket_id


def fit_font(draw, name):
    """Find the largest font size that fits inside the name area."""

    font_size = MAX_FONT_SIZE

    # Decrease the font size until the name fits within the available width.
    while font_size >= MIN_FONT_SIZE:
        font = ImageFont.truetype(FONT_PATH, font_size)
        bbox = draw.textbbox((0, 0), name, font=font)

        text_width = bbox[2] - bbox[0]

        if text_width <= BOX_RIGHT - BOX_LEFT:
            return font, bbox

        font_size -= FONT_STEP

    # Use the minimum font size if the name is still too wide.
    font = ImageFont.truetype(FONT_PATH, MIN_FONT_SIZE)
    bbox = draw.textbbox((0, 0), name, font=font)

    return font, bbox


def generate_ticket(name, index):
    """Generate and save a personalized ticket for one person."""

    # Open the ticket template while preserving its transparency.
    img = Image.open(IMAGE_PATH).convert("RGBA")
    draw = ImageDraw.Draw(img)

    # Find an appropriate font size for the person's name.
    font, bbox = fit_font(draw, name)

    # Calculate the dimensions of the rendered text.
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    # Center the name horizontally and vertically in its designated area.
    x = BOX_LEFT + ((BOX_RIGHT - BOX_LEFT) - text_width) / 2
    y = BOX_TOP + ((BOX_BOTTOM - BOX_TOP) - text_height) / 2

    # Draw the person's name on the ticket.
    draw.text(
        (x - bbox[0], y - bbox[1]),
        name,
        font=font,
        fill=TEXT_COLOR,
    )

    # Generate and insert a unique QR code.
    ticket_id = generate_qr_code(img)

    # Use the row number to avoid overwriting tickets with identical names.
    filename = f"ticket_{index:04d}.pdf"
    output_path = os.path.join(OUTPUT_DIR, filename)

    # Save the ticket as a PDF file.
    img.save(output_path, "PDF", resolution=300.0)

    # Display the ticket information.
    print(f"Generated: {output_path} | Name: {name} | ID: {ticket_id}")

    return ticket_id


def main():
    """Read the CSV file and generate tickets for all listed names."""

    # Verify that the required input files exist.
    if not os.path.isfile(CSV_PATH):
        raise FileNotFoundError(f"CSV file not found: {CSV_PATH}")

    if not os.path.isfile(IMAGE_PATH):
        raise FileNotFoundError(f"Ticket template not found: {IMAGE_PATH}")

    if not os.path.isfile(FONT_PATH):
        raise FileNotFoundError(f"Font file not found: {FONT_PATH}")

    # Read names from the CSV file using UTF-8 encoding.
    df = pd.read_csv(CSV_PATH, encoding="utf-8")

    # Ensure the required column exists.
    if "Full Name" not in df.columns:
        raise ValueError("The CSV file must contain a 'Full Name' column.")

    # Generate one ticket for each non-empty name.
    generated_count = 0

    for index, row in df.iterrows():
        # Skip missing names and remove unnecessary whitespace.
        if pd.isna(row["Full Name"]):
            continue

        name = str(row["Full Name"]).strip()

        if not name:
            continue

        # Generate the ticket and increment the counter.
        generate_ticket(name, index + 1)
        generated_count += 1

        # Wait before generating the next ticket, if configured.
        if DELAY > 0:
            time.sleep(DELAY)

    print(f"\nCompleted! Generated {generated_count} tickets.")


# Run the program only when this file is executed directly.
if __name__ == "__main__":
    main()
