from fpdf import FPDF
import os

OUT_DIR = "/home/antigravity/faisal-town-phase-2/assets/pdfs"
os.makedirs(OUT_DIR, exist_ok=True)


class BrandPDF(FPDF):
    def header(self):
        self.set_fill_color(13, 59, 46)
        self.rect(0, 0, 210, 24, "F")
        self.set_text_color(243, 215, 124)
        self.set_font("Helvetica", "B", 14)
        self.set_xy(12, 6)
        self.cell(0, 6, "FAISAL TOWN PHASE 2 - ISLAMABAD", ln=True)
        self.set_text_color(220, 232, 227)
        self.set_font("Helvetica", "", 9)
        self.set_x(12)
        self.cell(0, 5, "Developed by Zedem International (Pvt.) Ltd. | Thalian Interchange, M-2 Motorway", ln=True)
        self.ln(8)

    def footer(self):
        self.set_y(-14)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(100, 110, 106)
        self.cell(0, 8, f"Updated December 2026 | Page {self.page_no()}", align="C")


def make_payment_plan_pdf():
    pdf = BrandPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=18)

    pdf.set_text_color(13, 59, 46)
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, "Payment Plan 2026-2027 (Residential & Commercial)", ln=True)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(60, 70, 66)
    pdf.multi_cell(0, 5.5, "Effective November 2, 2026 onwards. All residential plot prices include development charges. A 15% special discount applies on lump-sum payments.")
    pdf.ln(4)

    # Table 1: Model Block / Sector W / K / T
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(13, 59, 46)
    pdf.cell(0, 8, "1. Model Block (Sectors O, Q, R, T), Sector W & K Block", ln=True)

    headers = ["Plot Size", "Total Price (PKR)", "Down Payment", "42 Monthly Inst.", "15% Lump Sum"]
    widths = [32, 38, 38, 42, 40]
    rows = [
        ["5.56 Marla", "3,995,000", "1,475,000", "60,000 / mo", "3,380,000"],
        ["8 Marla", "5,490,000", "1,990,000", "83,333 / mo", "4,650,000"],
        ["10.89 Marla", "7,250,000", "2,550,000", "111,905 / mo", "6,150,000"],
        ["14.22 Marla", "9,090,000", "3,190,000", "140,476 / mo", "7,690,000"],
        ["1 Kanal", "12,290,000", "4,290,000", "190,476 / mo", "10,390,000"],
        ["2 Kanal", "23,500,000", "7,900,000", "371,428 / mo", "19,990,000"],
    ]

    pdf.set_fill_color(13, 59, 46)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 9.5)
    for h, w in zip(headers, widths):
        pdf.cell(w, 8, h, border=1, fill=True, align="C")
    pdf.ln()

    pdf.set_text_color(30, 35, 33)
    pdf.set_font("Helvetica", "", 9.5)
    for r in rows:
        for val, w in zip(r, widths):
            pdf.cell(w, 7.5, val, border=1, align="C")
        pdf.ln()

    pdf.ln(6)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(13, 59, 46)
    pdf.cell(0, 8, "2. Sector P (The Caladan) Discounted Launch Rates", ln=True)
    p_rows = [
        ["5.56 Marla", "4,930,000", "1,580,000", "79,762 / mo", "4,190,000"],
        ["8 Marla", "6,930,000", "2,130,000", "114,286 / mo", "5,890,000"],
        ["10.89 Marla", "9,165,000", "2,765,000", "152,381 / mo", "7,790,000"],
        ["14.22 Marla", "11,518,000", "3,418,000", "192,857 / mo", "9,790,000"],
        ["1 Kanal", "15,870,000", "4,670,000", "266,667 / mo", "13,490,000"],
        ["2 Kanal", "30,576,000", "8,976,000", "514,286 / mo", "25,990,000"],
    ]
    pdf.set_fill_color(13, 59, 46)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 9.5)
    for h, w in zip(headers, widths):
        pdf.cell(w, 8, h, border=1, fill=True, align="C")
    pdf.ln()

    pdf.set_text_color(30, 35, 33)
    pdf.set_font("Helvetica", "", 9.5)
    for r in p_rows:
        for val, w in zip(r, widths):
            pdf.cell(w, 7.5, val, border=1, align="C")
        pdf.ln()

    pdf.ln(6)
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(13, 59, 46)
    pdf.cell(0, 7, "3. Commercial Plots (B+G+6 Approved) & Prime Charges", ln=True)
    pdf.set_font("Helvetica", "", 9.5)
    pdf.set_text_color(45, 55, 52)
    pdf.multi_cell(0, 5.5, (
        "- Sector O Commercial: PKR 161,000 / Sq.Yd (Corner: PKR 177,000 / Sq.Yd), 25% Down, 48 Monthly Installments.\n"
        "- Gateway Commercial (12.22 Marla): PKR 49,254,000 (15% Lump Sum: PKR 41,875,000).\n"
        "- 350ft Main Boulevard Commercial (14.44 Marla): PKR 58,198,000 (Lump Sum: PKR 49,477,000).\n"
        "- Prime Location Charges: Corner +10%, Main Road +10%, Park Facing +5%, Corner + Main Road +15%."
    ))

    pdf.output(os.path.join(OUT_DIR, "faisal-town-phase-2-payment-plan-2026-2027.pdf"))


def make_master_plan_pdf():
    pdf = BrandPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=18)

    pdf.set_text_color(13, 59, 46)
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, "Master Plan & Sectors Overview (80,000+ Kanals)", ln=True)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(60, 70, 66)
    pdf.multi_cell(0, 5.5, "Faisal Town Phase 2 spans over 80,000 Kanals (expandable to 200,000 Kanals) adjacent to Thalian Interchange on the M-2 Motorway, Rawalpindi Ring Road, and Chakri Road.")
    pdf.ln(4)

    sections = [
        ("Key Sectors & Blocks (Sectors A to X)", [
            "Sector O (Model Block): Flagship residential & B+G+6 commercial hub with fast-track development.",
            "Sectors Q, R & T: Prime Model Block extension near Thalian Interchange and Ring Road.",
            "Sector W (Ring Road Block): Direct proximity to Rawalpindi Ring Road and M-2 Motorway.",
            "Sector P (The Caladan): Discounted launch block with PKR 25,000 registration option.",
            "Sector X (Ring Road Executive District): Eastern side of Overseas Enclave, wide boulevards.",
            "Overseas Enclave: Dedicated gated enclave tailored for overseas Pakistanis.",
            "N Block & K Block: Central residential blocks connected via 365ft Main Boulevard.",
            "Education City & Sports City: Dedicated zones for campuses, medical college, cricket & sports complex.",
            "Faisal Jewel & Faisal Heights: High-rise luxury commercial and residential apartment towers."
        ]),
        ("Core Infrastructure & Amenities", [
            "350ft - 365ft Wide Main Boulevard and 40ft minimum internal carpeted streets.",
            "100% Underground Electricity, Water, and Gas distribution network.",
            "24/7 Gated Security, CCTV monitoring, and trained patrolling units.",
            "Grand Central Mosque, sector mosques, lush green belts, and family parks.",
            "5-10 minutes drive from New Islamabad International Airport and Capital Smart City."
        ])
    ]

    for title, bullets in sections:
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_text_color(13, 59, 46)
        pdf.cell(0, 8, title, ln=True)
        pdf.set_font("Helvetica", "", 9.5)
        pdf.set_text_color(35, 42, 40)
        for b in bullets:
            pdf.set_x(pdf.l_margin)
            pdf.multi_cell(190, 5.5, "- " + b)
        pdf.ln(4)

    pdf.output(os.path.join(OUT_DIR, "faisal-town-phase-2-master-plan-overview.pdf"))


if __name__ == "__main__":
    make_payment_plan_pdf()
    make_master_plan_pdf()
    print("PDFs generated:", os.listdir(OUT_DIR))
