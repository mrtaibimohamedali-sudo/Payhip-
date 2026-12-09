"""Design engine for Scattered to Sorted printables.

One place for the brand look (Lexend, calm palette, big writing space) so every product is
consistent. Pages are drawn top-down in points; every writing area also gets a fillable PDF field
so the file can be typed into on a computer/iPad, and still prints clean.

    doc = Doc("out.pdf", size="letter", ink="color")
    y = doc.page("Today", "Just one page. Start anywhere.")
    doc.box(doc.M, y, 200, 120, "Brain dump", multiline=True)
    doc.end(); doc.save()
"""
from pathlib import Path

from reportlab.lib.colors import HexColor, Color
from reportlab.lib.pagesizes import LETTER, A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

FONTS = Path(__file__).parent / "fonts"
for w in (400, 500, 600, 700):
    pdfmetrics.registerFont(TTFont(f"Lexend-{w}", str(FONTS / f"Lexend-{w}.ttf")))

THEMES = {
    "color": dict(ink="#241f2b", muted="#6b6474", line="#b9cbbd", accent="#2f6b4f",
                  fill="#eef4ef", warm="#fdf1d6", lav="#efe9fb", gold="#f4b63f"),
    # low-ink: no filled areas, grey lines, black text
    "lowink": dict(ink="#1e1e1e", muted="#555555", line="#9a9a9a", accent="#1e1e1e",
                   fill=None, warm=None, lav=None, gold="#1e1e1e"),
}
CLEAR = Color(1, 1, 1, alpha=0)


class Doc:
    def __init__(self, path, size="letter", ink="color", brand="Scattered to Sorted"):
        self.W, self.H = LETTER if size == "letter" else A4
        self.M = 40  # page margin
        self.t = {k: (HexColor(v) if v else None) for k, v in THEMES[ink].items()}
        self.c = canvas.Canvas(str(path), pagesize=(self.W, self.H))
        self.c.setTitle(brand)
        self.brand, self.n, self.fields = brand, 0, 0

    # helpers -------------------------------------------------------------
    def Y(self, y):
        return self.H - y

    def _name(self):
        self.fields += 1
        return f"f{self.fields}"

    def text(self, x, y, s, size=11, weight=400, color="ink", align="left"):
        c = self.c
        c.setFillColor(self.t[color])
        c.setFont(f"Lexend-{weight}", size)
        draw = {"left": c.drawString, "center": c.drawCentredString, "right": c.drawRightString}[align]
        draw(x, self.Y(y) - size * 0.8, s)

    def wrap(self, x, y, w, s, size=11, weight=400, color="ink", lead=1.45):
        """Draw wrapped text; returns the y below it."""
        words, line = s.split(), ""
        for word in words:
            test = f"{line} {word}".strip()
            if pdfmetrics.stringWidth(test, f"Lexend-{weight}", size) > w and line:
                self.text(x, y, line, size, weight, color)
                y, line = y + size * lead, word
            else:
                line = test
        if line:
            self.text(x, y, line, size, weight, color)
            y += size * lead
        return y

    # building blocks -----------------------------------------------------
    def page(self, title, subtitle=None):
        self.n += 1
        c, M = self.c, self.M
        self.text(M, M, title, 30, 700)
        if subtitle:
            self.text(M, M + 42, subtitle, 11.5, 400, "muted")
        c.setStrokeColor(self.t["accent"]); c.setLineWidth(2.2)
        c.line(M, self.Y(M + 66), M + 46, self.Y(M + 66))
        return M + 84

    def end(self):
        self.text(self.W / 2, self.H - 28, f"{self.brand}  ·  ADHD-friendly printables", 8, 400, "muted", "center")
        self.c.showPage()

    def box(self, x, y, w, h, label=None, fill=None, field=True, multiline=True, hint=None, r=12):
        """Rounded writing area with a label on top; y is the top edge. Returns the bottom y."""
        c = self.c
        c.setStrokeColor(self.t["line"]); c.setLineWidth(1.1)
        f = self.t.get(fill) if fill else None
        if f:
            c.setFillColor(f)
        c.roundRect(x, self.Y(y + h), w, h, r, stroke=1, fill=1 if f else 0)
        top = y + 12
        if label:
            self.text(x + 14, top, label, 11.5, 600)
            top += 20
        if hint:
            self.text(x + 14, top, hint, 9, 400, "muted")
            top += 15
        if field:
            self.c.acroForm.textfield(name=self._name(), x=x + 10, y=self.Y(y + h - 8), width=w - 20,
                                      height=h - (top - y) - 8, borderWidth=0, fillColor=CLEAR,
                                      textColor=self.t["ink"], fontName="Helvetica", fontSize=10,
                                      fieldFlags="multiline" if multiline else "")
        return y + h

    def check(self, x, y, s=15):
        """Checkbox square (top-left at x,y)."""
        c = self.c
        c.setStrokeColor(self.t["accent"]); c.setLineWidth(1.5)
        c.roundRect(x, self.Y(y + s), s, s, 3.5, stroke=1, fill=0)
        c.acroForm.checkbox(name=self._name(), x=x + 1, y=self.Y(y + s) + 1, size=s - 2, buttonStyle="check", borderColor=CLEAR,
                            borderWidth=0, fillColor=CLEAR, textColor=self.t["accent"])

    def line(self, x, y, w, field=True):
        """Writing line; y is where the line sits. Field sits just above it."""
        c = self.c
        c.setStrokeColor(self.t["line"]); c.setLineWidth(1)
        c.line(x, self.Y(y), x + w, self.Y(y))
        if field:
            c.acroForm.textfield(name=self._name(), x=x, y=self.Y(y) + 1, width=w, height=16, borderWidth=0,
                                 fillColor=CLEAR, textColor=self.t["ink"], fontName="Helvetica", fontSize=10)

    def circles(self, x, y, labels, d=13, gap=14, size=9.5):
        """Row of tick circles with labels (energy, mood...). Returns x after the row."""
        c = self.c
        for lab in labels:
            c.setStrokeColor(self.t["accent"]); c.setLineWidth(1.3)
            c.circle(x + d / 2, self.Y(y + d / 2), d / 2, stroke=1, fill=0)
            c.acroForm.checkbox(name=self._name(), x=x + 1.5, y=self.Y(y + d) + 1.5, size=d - 3,
                                buttonStyle="circle", shape="circle", borderColor=CLEAR, borderWidth=0, fillColor=CLEAR, textColor=self.t["accent"])
            self.text(x + d + 5, y + 1.5, lab, size, 400)
            x += d + 5 + pdfmetrics.stringWidth(lab, "Lexend-400", size) + gap
        return x

    def save(self):
        self.c.save()
