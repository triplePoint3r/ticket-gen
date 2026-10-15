# 🎟️ Ticket Generator

A simple Python tool that automatically generates personalized event tickets from a list of names stored in a CSV file.

Each ticket includes a customized attendee name and a unique QR code, using a predefined ticket design.

## ✨ Features

- **Automatic Ticket Generation** — Generate individual tickets for multiple attendees.
- **Personalized Names** — Add each attendee's name to a predefined ticket template.
- **Unique QR Codes** — Generate a unique UUID-based identifier and QR code for every ticket.
- **Automatic Font Sizing** — Adjust the font size to fit names within the designated area.
- **PDF Export** — Save each ticket as an individual PDF file.
- **CSV Integration** — Read attendee names directly from a CSV file.
- **Configurable Layout** — Customize text positions, QR code placement, font sizes, and colors.
- **Input Validation** — Check that required files and CSV columns exist before processing.

## 🛠️ Built With

- Python
- Pandas
- Pillow (PIL)
- qrcode

## ⚙️ Requirements

- Python 3.10 or newer
- A ticket template image named `ticket.png`
- A CSV file named `names.csv`
- A compatible font file

## 🚀 Installation

Clone the repository:

```bash
git clone <repository-url>
cd ticket-generator
```

Install the dependencies:

```bash
pip install pandas pillow qrcode
```

## 📄 Preparing the CSV File

Create a `names.csv` file with a column named `Full Name`:

```csv
Full Name
Ahmad Ali
Mohammad Khaled
Sara Ahmad
```

## ▶️ Usage

Run the script:

```bash
python main.py
```

The program reads the names from the CSV file, generates personalized tickets, and saves the resulting PDF files in the `tickets/` directory.

Example output:

```text
tickets/
├── ticket_0001.pdf
├── ticket_0002.pdf
└── ticket_0003.pdf
```

## 🎨 Customization

You can customize the ticket layout by modifying the configuration variables in `main.py`.

| Variable                  | Description                               |
| ------------------------- | ----------------------------------------- |
| `IMAGE_PATH`              | Ticket template image                     |
| `CSV_PATH`                | Input CSV file                            |
| `FONT_PATH`               | Font used for attendee names              |
| `BOX_LEFT`, `BOX_TOP`     | Top-left coordinates of the name area     |
| `BOX_RIGHT`, `BOX_BOTTOM` | Bottom-right coordinates of the name area |
| `QR_SIZE`                 | QR code dimensions                        |
| `QR_X`, `QR_Y`            | QR code position                          |
| `TEXT_COLOR`              | Attendee name color                       |
| `DELAY`                   | Pause between generating tickets          |

**Note:** Coordinates must match the dimensions and layout of your ticket template.

## 🔐 QR Code Information

Each ticket receives a randomly generated UUID-based identifier encoded in its QR code.

The current implementation generates unique identifiers but does not provide a verification server or prevent copied QR codes from being reused. For production use, store ticket identifiers in a database and validate them during check-in.

## 📝 Notes

- The output directory is created automatically.
- Empty names are skipped.
- The CSV file must contain the `Full Name` column.
- PDF output requires appropriate handling of transparent image backgrounds.
- The ticket template and font path must be configured for your environment.
