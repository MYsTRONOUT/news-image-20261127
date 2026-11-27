# generate.py — draws the dense 45-story front page for 27 Nov 2026.
# Run: python3 generate.py  -> writes entry.png (1024x1024, <=1 MiB).
# Deterministic: no network, no randomness, no timestamps in the image.
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
MARGIN = 26
COL_W = 310
GAP = 21
PAPER = (253, 252, 247)
INK = (17, 17, 17)
RED = (178, 34, 34)
GREY = (110, 110, 110)
RULE = (200, 198, 190)

def font(name, size):
    paths = [
        f"/usr/share/fonts/truetype/dejavu/{name}.ttf",
        f"/usr/share/fonts/truetype/liberation/{name}.ttf",
        f"/usr/share/fonts/truetype/noto/{name}.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)

F_MAST = lambda s: font("DejaVuSerif-Bold", s)
F_HEAD = lambda s: font("DejaVuSans-Bold", s)
F_DEK = lambda s: font("DejaVuSans", s)
F_KICK = lambda s: font("DejaVuSans-Bold", s)

LEADS = [
    ("KUWAIT  •  IRAN DENIES ROLE",
     "Iranian drone strike kills two Italians in Kuwait",
     "Tehran denies responsibility as Rome demands answers after the overnight attack."),
    ("TRADE  •  SECTION 301",
     "Trump unveils new tariffs on 14 trading partners",
     "China faces up to 40%; deal-rate caps keep most duties lower pending talks."),
    ("GAZA  •  CEASEFIRE STRAINED",
     "Israel threatens to displace one million Gazans",
     "Katz ultimatum unless Hamas disarms, as assassinations of its leaders intensify."),
]

# Each column: list of (section header, [(headline, dek), ...]).
COLUMNS = [
    [("WAR & DIPLOMACY", [
        ("Zelensky: US too focused on Middle East",
         "Kyiv says Washington is not pushing Russia enough."),
        ("Kushner: Putin uninterested in ceasefire",
         "Envoy says the territorial gap cannot be bridged."),
        ("US delays Patriot missiles for Ukraine",
         "Kyiv calls them its only ballistic-missile shield."),
        ("EU approves \u20ac45bn for Ukraine",
         "First half of a two-year \u20ac90bn support programme."),
        ("Russia warns nuclear war \u2018inching closer\u2019",
         "Diplomat blames NATO drills and Baltic tensions."),
        ("Ukraine's sea drones now span to Libya",
         "Kyiv claims Sparta II and Merkury strikes days apart."),
        ("34 nations: stop Russia's chemical use",
         "Joint call to end toxic agents in Ukraine."),
        ("Houthis hit Saudi refinery at Jizan",
         "Brent crude jumps to $96.44 on Red Sea disruption."),
        ("Kim vows more nuclear weapons",
         "Pyongyang brushes off Trump's latest overture."),
        ("N. Korea halts military aid to Russia",
         "Ukrainian intelligence reports the supply line stopped."),
        ("China vows retaliation over US tariffs",
         "Beijing calls the Section 301 probe unilateralism."),
        ("UK migration falls to lowest since 1997",
         "Net arrivals drop to a 29-year low, pandemic aside."),
        ("Britain calls up 100,000 reservists",
         "London cites the growing threat from Russia."),
        ("France risks presidential vote debacle",
         "Mainstream parties face a race with no clear candidate."),
    ])],
    [("MARKETS & MONEY", [
        ("European stocks rebound sharply",
         "DAX +2.08%, FTSE +1.75%, CAC +1.61%."),
        ("Gold holds at $3,594; bitcoin $60,448",
         "Haven demand steady as US markets shut."),
        ("Bank of Korea hikes rate to 3.25%",
         "Third rise this year, in a non-unanimous vote."),
        ("Nvidia halts chip shipments to SE Asia",
         "Four nations hit by new US export rules."),
        ("Nvidia whipsaws after Huang return",
         "Shares +31.5% Monday, then \u22129.5% in two sessions."),
        ("Amazon chip beats Nvidia on value",
         "Trainium3 tops GB300 on value, SemiAnalysis says."),
        ("US GDP revised up to 4.3%",
         "Trump demands a probe into \u2018FAKE\u2019 growth figures."),
        ("Indonesia's economy grows 5.47%",
         "Q3 beats G20 average; Jakarta targets 8% by 2029."),
        ("Indonesia plans 0.5% palm oil fee",
         "Levy on export sales proposed by trade regulator."),
        ("Trafigura to close Dutch zinc smelter",
         "Nyrstar plant shuts amid high energy costs."),
        ("China cuts petrol and diesel prices",
         "Gasoline down RMB 440 a tonne, diesel RMB 425."),
    ]),
     ("DISASTERS", [
        ("Bangkok refinery fire injures several",
         "Several injured as Bangchak shuts all units."),
        ("Tanker capsizes off Ibiza, one dead",
         "One killed as 7,000-tonne diesel tanker goes down."),
        ("Cairo crash driver arrested, 31 dead",
         "Driver held after the crash that killed 31."),
    ])],
    [("THE REST OF THE DAY", [
        ("Indonesia mine flood kills 13, traps 13",
         "Rescue race for 13 workers 100m underground."),
        ("Hong Kong tower fire killed 168",
         "\u2018My dad's watch stopped the moment he died.\u2019"),
        ("Cheaper HIV jab reaches Africa",
         "Prevention shot brings hope to millions."),
        ("Bali warned of extreme weather",
         "Heavy rain, floods and landslides feared to Nov 30."),
        ("Gaza floods swamp displaced tents",
         "Four dead as embankment collapses in Deir al-Balah."),
        ("Depardieu to stand trial for rape",
         "French court rules on alleged 2018 assault of actress."),
        ("German sold boats to smuggling gangs",
         "BBC finds dealer supplied Channel crossings."),
        ("FIFA hit by cyberattack",
         "\u2018Limited\u2019 personal and business data stolen."),
        ("Storm wrecks US Thanksgiving travel",
         "Macy's parade postponed; 500,000 lose power."),
        ("Musk: every US child gets SpaceX shares",
         "Two shares each, the billionaire claims."),
        ("Gukesh, Sindarov draw chess Game 3",
         "Marathon Berlin Defence ends level in Geneva."),
        ("Sinner out of Australian Open 2027",
         "Knee surgery sidelines the world No. 2."),
        ("Britain beats Germany in Davis Cup",
         "2-1 win in Bologna quarter-final."),
        ("Verstappen wins Las Vegas Grand Prix",
         "Red Bull star beats Norris and Piastri."),
    ])],
]

def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # Masthead band.
    d.rectangle([0, 0, W, 88], fill=INK)
    d.text((MARGIN, 22), "THE WORLD IN ONE PAGE", font=F_MAST(40), fill=(255, 255, 255))
    tag = "45 STORIES"
    d.text((W - MARGIN - F_HEAD(22).getlength(tag), 34), tag, font=F_HEAD(22), fill=(255, 120, 90))
    # Dateline row.
    d.text((MARGIN, 98), "FRIDAY, 27 NOVEMBER 2026", font=F_HEAD(16), fill=INK)
    right = "SUMMED UP IN ONE IMAGE"
    d.text((W - MARGIN - F_DEK(13).getlength(right), 101), right, font=F_DEK(13), fill=GREY)
    d.line([(MARGIN, 124), (W - MARGIN, 124)], fill=INK, width=2)
    # Leads.
    y = 138
    for kicker, head, dek in LEADS:
        d.text((MARGIN, y), kicker, font=F_KICK(12), fill=RED)
        y += 18
        for ln in wrap(head, F_MAST(25), W - 2 * MARGIN):
            d.text((MARGIN, y), ln, font=F_MAST(25), fill=INK)
            y += 30
        for ln in wrap(dek, F_DEK(14), W - 2 * MARGIN):
            d.text((MARGIN, y), ln, font=F_DEK(14), fill=(60, 60, 60))
            y += 18
        y += 8
        d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=1)
        y += 10
    # Columns.
    col_y0 = y + 2
    for ci, blocks in enumerate(COLUMNS):
        x = MARGIN + ci * (COL_W + GAP)
        cy = col_y0
        for header, items in blocks:
            d.text((x, cy), header, font=F_KICK(12), fill=RED)
            cy += 18
            d.line([(x, cy), (x + COL_W, cy)], fill=INK, width=1)
            cy += 8
            for head, dek in items:
                for ln in wrap(head, F_HEAD(13), COL_W):
                    d.text((x, cy), ln, font=F_HEAD(13), fill=INK)
                    cy += 15
                for ln in wrap(dek, F_DEK(11), COL_W):
                    d.text((x, cy), ln, font=F_DEK(11), fill=(70, 70, 70))
                    cy += 13
                cy += 3
                d.line([(x, cy), (x + COL_W, cy)], fill=RULE, width=1)
                cy += 6
    # Footer.
    foot = "Sources: BBC, NYT, Reuters, AP, CNN, FT, NPR, Al Jazeera  •  Compiled Friday 27 November 2026  •  45 stories"
    fw = F_DEK(11).getlength(foot)
    d.text(((W - fw) / 2, H - 26), foot, font=F_DEK(11), fill=GREY)
    return img

if __name__ == "__main__":
    img = draw()
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size, os.path.getsize("entry.png"), "bytes")
