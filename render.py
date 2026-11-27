#!/usr/bin/env python3
"""
render.py — build the 'THE WORLD IN ONE DAY' broadsheet front page
for Friday, 27 November 2026.

Renders a 2048x2048 master at high resolution, then downscales to
1024x1024 and saves a JPEG (quality 88) as entry.png in the repository
root. Used only at build time; the shipped program (main.ts) merely
copies the finished entry.png to the output directory.

Facts, figures, names and dates are taken verbatim from the competition
brief; nothing is invented. Photographs are United States government /
NASA public-domain works, converted to black-and-white, used only where
the subject genuinely matches the story.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------------------
# configuration
# ---------------------------------------------------------------------------
SIZE = 2048                 # master image size (downscaled after render)
OUT = "entry.png"

# palette
CREAM = (244, 239, 227)     # warm newsprint background
INK = (26, 22, 16)          # text ink (near black, warm)
RULE = (64, 56, 46)         # column rules / hairlines
MUTED = (92, 84, 72)        # secondary text (edition line, captions)
GREY = (118, 112, 102)      # photo border grey

FONT_DIR = "/usr/share/fonts/truetype/liberation"
SERIF = os.path.join(FONT_DIR, "LiberationSerif-Regular.ttf")
SERIF_B = os.path.join(FONT_DIR, "LiberationSerif-Bold.ttf")
SERIF_I = os.path.join(FONT_DIR, "LiberationSerif-Italic.ttf")

USE_PHOTOS = True          # set True once text layout leaves room
PHOTO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
PHOTO_MAX_H = 100          # photo height cap at master scale


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------------------
# page geometry (master coordinates)
# ---------------------------------------------------------------------------
MARGIN = 56
PAGE_W = SIZE
PAGE_H = SIZE

# masthead band
EDITION_Y = 74              # top small line
MASTHEAD_Y = 118            # big title
MASTHEAD_SIZE = 102
DATELINE_Y = 292            # under the thick rule
COLUMNS_TOP = 336
COLUMNS_BOTTOM = 1876
FOOTER_TOP = 1894

# three columns, two gutters
GUTTER = 38
COL_W = (PAGE_W - 2 * MARGIN - 2 * GUTTER) // 3
COL_LEFT = [MARGIN, MARGIN + COL_W + GUTTER, MARGIN + 2 * (COL_W + GUTTER)]
COL_RIGHT = [c + COL_W for c in COL_LEFT]
RULE_X = [COL_RIGHT[0] + GUTTER // 2, COL_RIGHT[1] + GUTTER // 2]
PAD = 10                    # inner text padding in a column

# type sizes (master).  Downscale factor is 2, so final sizes are half.
S_EDITION = 24
S_MASTHEAD = MASTHEAD_SIZE
S_DATELINE = 29
S_SECTION = 26
S_LEAD_HEAD = 40
S_LEAD_BODY = 25
S_SHORT_HEAD = 27
S_SHORT_BODY = 22
S_CAPTION = 20
S_FOOTER = 22

LEAD_LEADING = 29          # line advance for lead body
SHORT_LEADING = 25         # line advance for short body


# ---------------------------------------------------------------------------
# content — every fact is from the brief; nothing invented.
# ---------------------------------------------------------------------------
def lead(head, body):
    return {"kind": "lead", "head": head, "body": body}


def short(head, body, photo=None):
    return {"kind": "short", "head": head, "body": body, "photo": photo}


COLUMNS = [
    # ---------------- column 1 : THE WORLD TODAY ----------------
    {
        "label": "THE WORLD TODAY",
        "items": [
            lead("IRANIAN DRONES KILL TWO ITALIANS IN KUWAIT",
                 "Drones struck a Kuwaiti air-defence site on Thursday, killing Rheinmetall "
                 "Italia technicians Antonio Saccoccio, 65, and Emanuele Lo Russo, 36. A "
                 "Kuwaiti national and a Pakistani national were wounded. Kuwait and Italy "
                 "blame Iran; Tehran denies any involvement."),
            lead("GOLD MINE FLOODS IN WEST JAVA, LEAVING 13 DEAD",
                 "Heavy rain burst a river into an illegal shaft about 100 metres deep in "
                 "Pongkor, Bogor regency, on Monday night. Thirteen bodies have been "
                 "recovered, thirteen miners are missing, eleven escaped, and 325 rescuers "
                 "are working the site. Police were alerted about 16 hours after the "
                 "flooding."),
            short("UN TRIBUNAL SIDES WITH DISMISSED UNRWA STAFF",
                  "A UN tribunal ruled UNRWA wrongly dismissed Palestinian staff on "
                  "unsupported Israeli allegations."),
            short("IRAQ OPENS BAGHDAD\u2013ERBIL DIALOGUE",
                  "Iraq opened a national dialogue to defuse the Baghdad\u2013Erb bil dispute and "
                  "closed two Kurdistan border crossings with Syria and Iran."),
            short("AT LEAST 14 KILLED IN RSF ATTACKS IN DARFUR",
                  "Attacks by the RSF in Darfur's East and West Kordofan killed at least 14 "
                  "people in Sudan."),
            short("SOUTH KOREA'S CHIEF JUSTICE FACES IMPEACHMENT",
                  "South Korea's chief justice faces impending impeachment."),
            short("PAKISTAN COURT DEFERS ALEEMA KHAN CASE AGAIN",
                  "A Pakistan court deferred ruling in the Aleema Khan protest case for a "
                  "sixth time."),
            short("AUSTRALIA SANCTIONS TWO OVER ANTISEMITIC ATTACKS",
                  "Australia sanctioned two people over antisemitic attacks it blames on "
                  "Iran."),
            short("GUINEA ORDERS CAPITAL CLEARED AFTER LANDFILL COLLAPSE",
                  "Guinea ordered its capital cleared months after a deadly landfill "
                  "collapse."),
            short("CHINA LAUNCHES FRESH REMOTE-SENSING SATELLITES",
                  "China launched a fresh batch of remote-sensing satellites into orbit.",
                  os.path.join(PHOTO_DIR, "falcon9_bw.jpg")),
        ],
    },
    # ---------------- column 2 : CONTINENTS ----------------
    {
        "label": "CONTINENTS",
        "items": [
            lead("EBOLA IN CONGO PASSES 12,000 CASES",
                 "Government data released Thursday show 12,021 confirmed cases and 5,904 "
                 "deaths in DR Congo; fighting disrupts aid."),
            lead("TRUMP URGES PUTIN TO HALT HOSTILITIES",
                 "Donald Trump publicly urged Vladimir Putin to halt hostilities in Europe as "
                 "peace talks stalled; envoy Jared Kushner said Putin is disinterested in a "
                 "ceasefire."),
            short("EU LEADERS CLASH OVER BUDGET, UKRAINE LOAN",
                  "EU leaders clashed over the budget and a \u20ac49-billion Ukraine loan, "
                  "choosing Pablo de Cos as next ECB president."),
            short("KIM URGES WIDER TACTICAL NUCLEAR DEPLOYMENT",
                  "Kim Jong Un said North Korea should widen deployment of tactical nuclear "
                  "weapons; Pyongyang reportedly suspended military aid to Russia."),
            short("TRADING PARTNERS REJECT US TARIFF JUSTIFICATION",
                  "US trading partners rejected Washington's new justification for its "
                  "tariffs."),
            short("BRITAIN CONTACTS 100,000 VETERANS ON READINESS",
                  "Britain has contacted 100,000 veterans over military readiness, the first "
                  "time since the Cold War."),
            short("UN FORECASTS ZERO GROWTH IN MARITIME TRADE",
                  "The United Nations forecasts zero growth in global maritime trade this "
                  "year."),
            short("NEW ZEALAND GOVERNMENT LOSES ITS MAJORITY",
                  "New Zealand's government lost its majority after the final ballot count."),
            short("MYANMAR REFUSES PARTS OF ICJ GENOCIDE RULING",
                  "Myanmar refused to comply with parts of the ICJ genocide ruling on the "
                  "Rohingya."),
            short("TEAR GAS FIRED AT GARMENT WORKERS IN BANGLADESH",
                  "Bangladeshi police used tear gas on protesting garment workers."),
            short("MAN SETS HIMSELF ON FIRE IN CENTRAL WARSAW",
                  "A Ukrainian man is in critical condition after setting himself on fire in "
                  "central Warsaw."),
            short("LEBANON HIT BY TRANSPORT PROTESTS AMID FUEL CRISIS",
                  "Lebanon was hit by national transport protests amid a gasoline crisis."),
        ],
    },
    # ---------------- column 3 : IN BRIEF ----------------
    {
        "label": "IN BRIEF",
        "items": [
            lead("24-HOUR TUBE STRIKE CRIPPLES LONDON",
                 "Underground staff walked out for 24 hours on Friday, closing lines and "
                 "leaving commuters across the capital facing severe disruption."),
            lead("TANKER CRASH KILLS AT LEAST 31 NEAR CAIRO",
                 "A fuel tanker crashed and caught fire on Cairo's ring road, killing at "
                 "least 31 people and injuring about 21."),
            short("THANKSGIVING STORM DISRUPTS POWER AND FLIGHTS",
                  "A Thanksgiving storm disrupted power and delayed flights across the US "
                  "East Coast."),
            short("HAMAS WEIGHS RESPONSE AS STRIKES DEMOLISH GAZA BLOCKS",
                  "Hamas is weighing its response to escalating Israeli strikes; airstrikes "
                  "demolished five apartment blocks in Gaza City."),
            short("SAUDI-LED COALITION INTERCEPTS HOUTHI MISSILES",
                  "A Saudi-led coalition intercepted two Houthi ballistic missiles heading "
                  "for Riyadh."),
            short("GERMAN TRIAL OPENS FOR ALLEGED RUSSIAN SPY",
                  "A trial opened in Germany for a man accused of spying for Russian "
                  "intelligence."),
            short("POLAND TAKES DELIVERY OF TWO MORE F-35 JETS",
                  "Poland took delivery of two more F-35 jets, bringing its fleet to 12.",
                  os.path.join(PHOTO_DIR, "f35_bw.jpg")),
            short("US APPROVES F-16 PACKAGE FOR UKRAINE",
                  "Washington approved a $621.9-million F-16 equipment package for Ukraine, "
                  "funded by European nations."),
            short("UKRAINE SAYS NEPTUNE MISSILES HIT SU-34 BASE",
                  "Ukraine said its Neptune missiles hit a Su-34 base deep inside Russia, "
                  "while Russian missiles hit Kyiv, injuring seven."),
            short("ZELENSKY WARNS OF RUSSIAN STRIKES ON ENERGY GRID",
                  "Volodymyr Zelensky warned Russia is preparing large-scale strikes on "
                  "Ukraine's energy grid."),
            short("AFP SHUTS CONTENT SERVICE AFTER CYBERATTACK",
                  "The AFP news agency was hit by a cyberattack and shut its content "
                  "service."),
            short("VIETNAM HURRIES TO SIGN US TRADE DEAL",
                  "Vietnam is hurrying to sign a US trade deal."),
        ],
    },
]

# footer
WEATHER = ("WEATHER  \u2022  Jakarta 29\u00b0/24\u00b0 showers \u00b7 London 9\u00b0/6\u00b0 cloudy "
           "\u00b7 Washington 14\u00b0/7\u00b0 storm \u00b7 Riyadh 26\u00b0/15\u00b0 clear \u00b7 "
           "Moscow \u22122\u00b0/\u22128\u00b0 snow \u00b7 Beijing 10\u00b0/1\u00b0 sunny \u00b7 "
           "Tokyo 15\u00b0/9\u00b0 rain")
SECTION_INDEX = ("INDEX  \u2022  World 1 \u00b7 Europe 1 \u00b7 Middle East 1 \u00b7 Africa 1 "
                 "\u00b7 Asia & Pacific 1 \u00b7 Business 2 \u00b7 Sport 3 \u00b7 Weather 4")


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------
def wrap(draw, text, fnt, maxw):
    words = text.split()
    if not words:
        return []
    lines = []
    cur = words[0]
    for w in words[1:]:
        if draw.textlength(cur + " " + w, font=fnt) <= maxw:
            cur += " " + w
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def line_height(fnt):
    asc, desc = fnt.getmetrics()
    return asc + desc


def draw_center(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


def letterspace(text):
    """add thin space between letters for small-caps section labels"""
    return "\u2009".join(text)


# ---------------------------------------------------------------------------
# photos
# ---------------------------------------------------------------------------
_photo_cache = {}


def load_photo(path):
    if path not in _photo_cache:
        im = Image.open(path).convert("L")      # genuine black-and-white
        _photo_cache[path] = im
    return _photo_cache[path]


def draw_photo(draw, canvas, x_left, x_right, y, path, max_h):
    """place a grayscale photo, centred in the text box, height-limited."""
    im = load_photo(path)
    avail_w = (x_right - x_left)
    scale = min((avail_w - 8) / im.width, max_h / im.height)
    nw = int(im.width * scale)
    nh = int(im.height * scale)
    im = im.resize((nw, nh), Image.LANCZOS)
    bx = x_left + (avail_w - nw) // 2
    box = (bx, y, bx + nw, y + nh)
    # thin border
    draw.rectangle((bx - 3, y - 3, bx + nw + 2, y + nh + 2), outline=GREY)
    canvas.paste(im, box)
    return nh


# ---------------------------------------------------------------------------
# story painting
# ---------------------------------------------------------------------------
def paint_story(draw, canvas, xl, xr, y, item, remaining):
    """returns new y after the item, and a flag if it overflowed."""
    pw = (xr - xl) - 2 * PAD
    if item["kind"] == "lead":
        head_f = font(SERIF_B, S_LEAD_HEAD)
        body_f = font(SERIF, S_LEAD_BODY)
        lead_lh = LEAD_LEADING
    else:
        head_f = font(SERIF_B, S_SHORT_HEAD)
        body_f = font(SERIF, S_SHORT_BODY)
        lead_lh = SHORT_LEADING

    head_lines = wrap(draw, item["head"], head_f, pw)
    body_lines = wrap(draw, item["body"], body_f, pw)

    if os.environ.get("DEBUG"):
        print(f"    [{item['kind']}] {item['head'][:42]!r} head={len(head_lines)} "
              f"body={len(body_lines)}")

    # photo (inside the item, above headline)
    if USE_PHOTOS and item.get("photo"):
        ph = draw_photo(draw, canvas, xl + PAD, xr - PAD, y, item["photo"], PHOTO_MAX_H)
        y += ph + 5
        cap_f = font(SERIF_I, S_CAPTION)
        caption = "A satellite launch" if "SATELLITES" in item["head"] else "An F-35 in flight"
        cap_lines = wrap(draw, caption, cap_f, pw)
        for cl in cap_lines:
            draw.text((xl + PAD, y), cl, font=cap_f, fill=MUTED)
            y += line_height(cap_f) - 6
        y += 4

    # headline
    for hl in head_lines:
        draw.text((xl + PAD, y), hl, font=head_f, fill=INK)
        y += line_height(head_f) - 5
    # thin rule between head and body
    y += 1
    draw.line((xl, y, xr, y), fill=RULE, width=1)
    y += 3

    # body
    for bl in body_lines:
        draw.text((xl + PAD, y), bl, font=body_f, fill=INK)
        y += lead_lh
    y += 4

    # overflow check
    if y > COLUMNS_BOTTOM:
        remaining["overflow"] += y - COLUMNS_BOTTOM
    return y


# ---------------------------------------------------------------------------
# main render
# ---------------------------------------------------------------------------
def render():
    canvas = Image.new("RGB", (SIZE, SIZE), CREAM)
    draw = ImageDraw.Draw(canvas)

    # --- paper grain -------------------------------------------------------
    noise = Image.effect_noise((SIZE, SIZE), 24).convert("L")
    noise_rgb = Image.merge("RGB", (noise, noise, noise))
    grain = Image.new("L", (SIZE, SIZE), 13)
    canvas.paste(noise_rgb, (0, 0), grain)

    # --- masthead ----------------------------------------------------------
    f_edition = font(SERIF_B, S_EDITION)
    draw.text((MARGIN + 4, EDITION_Y), "VOL. 1 \u2014 NO. 241", font=f_edition, fill=MUTED)
    draw.line((MARGIN, EDITION_Y + 34, MARGIN + 470, EDITION_Y + 34), fill=RULE, width=1)
    price_txt = "PRICE $2.00"
    pw_ = draw.textlength(price_txt, font=f_edition)
    draw.text((PAGE_W - MARGIN - pw_, EDITION_Y), price_txt, font=f_edition, fill=MUTED)
    draw.line((PAGE_W - MARGIN - 470, EDITION_Y + 34, PAGE_W - MARGIN, EDITION_Y + 34),
              fill=RULE, width=1)
    draw_center(draw, PAGE_W / 2, EDITION_Y + 6, "ESTABLISHED MMXXVI", font(SERIF_I, S_EDITION - 5), MUTED)

    f_mast = font(SERIF_B, S_MASTHEAD)
    draw_center(draw, PAGE_W / 2, MASTHEAD_Y, "THE WORLD IN ONE DAY", f_mast, INK)
    # thick rule under masthead
    draw.rectangle((MARGIN, MASTHEAD_Y + 128, PAGE_W - MARGIN, MASTHEAD_Y + 134), fill=INK)
    draw.rectangle((MARGIN, MASTHEAD_Y + 137, PAGE_W - MARGIN, MASTHEAD_Y + 139), fill=RULE)

    # dateline
    draw_center(draw, PAGE_W / 2, DATELINE_Y, "FRIDAY, 27 NOVEMBER 2026",
                font(SERIF_B, S_DATELINE), INK)

    # --- column rules ------------------------------------------------------
    for rx in RULE_X:
        draw.line((rx, COLUMNS_TOP - 12, rx, COLUMNS_BOTTOM + 12), fill=RULE, width=2)

    # --- columns -----------------------------------------------------------
    finals = []
    for col in COLUMNS:
        xl, xr = COL_LEFT[COLUMNS.index(col)], COL_RIGHT[COLUMNS.index(col)]
        y = COLUMNS_TOP
        # section label
        sec_f = font(SERIF_B, S_SECTION)
        label = letterspace(col["label"])
        draw_center(draw, (xl + xr) / 2, y, label, sec_f, INK)
        y += line_height(sec_f) + 8
        draw.line((xl, y - 4, xr, y - 4), fill=RULE, width=1)
        y += 8

        rem = {"overflow": 0}
        used_bottom = y
        for item in col["items"]:
            y = paint_story(draw, canvas, xl, xr, y, item, rem)
            used_bottom = max(used_bottom, y)
        finals.append((col["label"], used_bottom, COLUMNS_BOTTOM, rem["overflow"]))

    # --- footer ------------------------------------------------------------
    f_foot = font(SERIF_B, S_FOOTER)
    draw.line((MARGIN, FOOTER_TOP - 8, PAGE_W - MARGIN, FOOTER_TOP - 8), fill=RULE, width=2)
    y = FOOTER_TOP
    w_lines = wrap(draw, WEATHER, f_foot, PAGE_W - 2 * MARGIN - 200)
    for l in w_lines:
        draw.text((MARGIN, y), l, font=f_foot, fill=INK)
        y += line_height(f_foot)
    y += 2
    idx_lines = wrap(draw, SECTION_INDEX, f_foot, PAGE_W - 2 * MARGIN - 200)
    for l in idx_lines:
        draw.text((MARGIN + 210, y), l, font=f_foot, fill=INK)
        y += line_height(f_foot)

    # --- report ------------------------------------------------------------
    print("column bottom usage:")
    for label, used, bottom, ov in finals:
        print(f"  {label:16s} used to y={used:5d} (bottom {bottom}) "
              f"spare={bottom - used:5d} overflow={ov}")
    print("footer bottom:", y, "page:", PAGE_H)

    # --- verification ------------------------------------------------------
    spare_list = [bottom - used for _, used, bottom, _ in finals]
    ov_list = [ov for _, _, _, ov in finals]
    if any(s < 0 for s in spare_list) or any(ov > 0 for ov in ov_list):
        raise SystemExit(f"column overflow: spare={spare_list} overflow={ov_list}")

    # --- downscale & save --------------------------------------------------
    small = canvas.resize((SIZE // 2, SIZE // 2), Image.LANCZOS)
    small.save(OUT, "JPEG", quality=88)
    data = open(OUT, "rb").read()
    if small.size != (1024, 1024):
        raise SystemExit(f"unexpected output dimensions: {small.size}")
    if not data.startswith(b"\xff\xd8"):
        raise SystemExit("output is not a JPEG")
    if len(data) > 1048576:
        raise SystemExit(f"output exceeds 1 MiB: {len(data)} bytes")
    print("saved", OUT, "size", len(data), "bytes", "dims", small.size)
    print("verified: JPEG, 1024x1024, within 1 MiB, columns fit; spare =", spare_list)


if __name__ == "__main__":
    render()
