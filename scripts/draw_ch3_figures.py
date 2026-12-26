#!/usr/bin/env python3
"""Draw the two Bab III figures (rig scheme and flowchart) as PDF.

Run: uv run --with matplotlib python scripts/draw_ch3_figures.py
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "thesis", "figures")
plt.rcParams.update({"font.family": "serif", "font.size": 10,
                     "font.serif": ["Times New Roman", "DejaVu Serif"],
                     "pdf.fonttype": 42})


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), bbox_inches="tight", pad_inches=0.05,
                metadata={"CreationDate": None})
    plt.close(fig)


def rig():
    fig, ax = plt.subplots(figsize=(6.0, 4.3))
    ax.set_xlim(0, 24)
    ax.set_ylim(0, 17)
    ax.set_aspect("equal")
    ax.axis("off")

    def rect(x, y, w, h, color, z=2):
        ax.add_patch(Rectangle((x, y), w, h, fc=color, ec="black", lw=1, zorder=z))

    def note(text, xy, at, ha="left"):
        ax.annotate(text, xy=xy, xytext=at, ha=ha, va="center", zorder=5,
                    arrowprops={"arrowstyle": "-", "lw": 0.8})

    rect(5, 0.5, 14, 1.8, "#d9d9d9")            # shaker table body
    rect(4.5, 2.3, 15, 0.7, "#6b6b6b")          # table top
    rect(10, 3, 4, 11, "#eef4f8")               # acrylic box
    rect(10.3, 3.3, 3.4, 8, "#c9a77a", 3)       # soil
    rect(9, 7, 1, 1.6, "#8fa9bf")               # transmitter
    rect(14, 7, 1, 1.6, "#8fa9bf")              # receiver
    rect(9.4, 3.5, 0.6, 0.5, "#ffffff")         # inlet
    rect(11.7, 14, 0.6, 0.5, "#ffffff")         # outlet
    ax.add_patch(Circle((16.2, 3.8), 0.8, fc="#ffffff", ec="black", zorder=3))
    ax.annotate("", xy=(13.6, 7.8), xytext=(10.4, 7.8), zorder=4,
                arrowprops={"arrowstyle": "->", "lw": 1.3})
    ax.text(12, 8.2, "gelombang P", ha="center", va="bottom", fontsize=8, zorder=5)
    ax.annotate("", xy=(14, 15.4), xytext=(10, 15.4),
                arrowprops={"arrowstyle": "<->", "lw": 0.8})
    ax.text(12, 15.6, "7 cm", ha="center", va="bottom")
    note("lubang keluar", (12.3, 14.25), (16, 14.25))
    note("kotak akrilik", (14, 12.6), (16, 12.6))
    note("sampel tanah", (13.4, 10.4), (16, 10.4))
    note("penerima\ngelombang P", (15, 7.8), (16.5, 7.8))
    note("akselerometer", (17, 3.8), (18, 4.6))
    note("meja getar", (19, 1.4), (20, 1.4))
    note("pemancar\ngelombang P", (9, 7.8), (7.5, 7.8), "right")
    note("lubang masuk air", (9.4, 3.75), (7.5, 4.6), "right")
    save(fig, "skema-alat.pdf")


def flowchart():
    fig, ax = plt.subplots(figsize=(5.4, 7.4))
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 28)
    ax.axis("off")
    x = 9

    def box(y, text, style="square,pad=0", color="#ffffff", w=11, h=1.7):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle=style,
                                    fc=color, ec="black", lw=1))
        ax.text(x, y, text, ha="center", va="center", fontsize=9)

    def diamond(y, text, w=5.0, h=1.6):
        ax.add_patch(Polygon([(x, y + h), (x + w, y), (x, y - h), (x - w, y)],
                             fc="#eef4f8", ec="black", lw=1))
        ax.text(x, y, text, ha="center", va="center", fontsize=9)

    def arrow(y1, y2):
        ax.annotate("", xy=(x, y2), xytext=(x, y1),
                    arrowprops={"arrowstyle": "->", "lw": 1})

    def back(y1, side, y2, edge):
        """From a diamond's right corner, up the side, into a box."""
        ax.plot([x + 5.0, side, side], [y1, y1, y2], color="black", lw=1)
        ax.annotate("", xy=(edge, y2), xytext=(side, y2),
                    arrowprops={"arrowstyle": "->", "lw": 1})
        ax.text(x + 5.2, y1 + 0.2, "Belum", fontsize=9, va="bottom")

    rnd = "round,pad=0,rounding_size=0.55"
    box(27, "Mulai", rnd, "#e6e6e6", 5, 1.3)
    box(24.7, "Uji awal tanah: ukuran butir,\nbatas Atterberg, berat jenis")
    box(22.2, "Kalibrasi alat dan uji pendahuluan")
    box(19.7, "Penyiapan sampel jenuh")
    box(17.2, "Pengukuran $V_{p0}$ sebelum digetarkan")
    box(14.7, "Penggetaran satu blok siklus")
    box(12.2, "Meja dihentikan, pengukuran $V_{p,N}$")
    diamond(9.1, "Semua blok\nselesai?")
    diamond(5.0, "Semua kondisi dan\nulangan selesai?")
    box(2.2, "Pengolahan data", h=1.3)
    box(0.2, "Selesai", rnd, "#e6e6e6", 5, 1.2)
    for a, b in [(26.35, 25.55), (23.85, 23.05), (21.35, 20.55), (18.85, 18.05),
                 (16.35, 15.55), (13.85, 13.05), (11.35, 10.7), (7.5, 6.6),
                 (3.4, 2.85), (1.55, 0.8)]:
        arrow(a, b)
    ax.text(x + 0.3, 7.05, "Ya", fontsize=9, va="center")
    ax.text(x + 0.3, 3.1, "Ya", fontsize=9, va="center")
    back(9.1, 16.6, 14.7, x + 5.5)
    back(5.0, 18.6, 19.7, x + 5.5)
    ax.set_ylim(-0.6, 28)
    save(fig, "diagram-alir.pdf")


if __name__ == "__main__":
    rig()
    flowchart()
