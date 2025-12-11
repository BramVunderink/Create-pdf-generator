from fpdf import FPDF

pdf = FPDF(orientation="p", unit="mm", format="a4")
# page 1
pdf.add_page()

pdf.set_font(family="Times", style="B", size=12)
pdf.cell(w=0, h=12, txt="Hello there!",
         align="L", ln=1)
pdf.set_font(family="Times", size=12)
pdf.cell(w=0, h=12, txt="Hi there!",
         align="L", ln=1,)

# page 2
pdf.add_page()

pdf.set_font(family="Times", style="B", size=12)
pdf.cell(w=0, h=12, txt="Hello there!",
         align="L", ln=1)
pdf.set_font(family="Times", size=12)
pdf.cell(w=0, h=12, txt="Hi there!",
         align="L", ln=1,)

pdf.output("output.pdf")
