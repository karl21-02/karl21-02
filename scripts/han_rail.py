"""Side elevation of a four-car electric train. Local bounds 1192 by 85."""


def train():
    """Return a self-contained SVG group, with the driving cab on the right."""
    parts = []
    emit = parts.append

    def begin(name):
        emit(f'<g id="rr-{name}">')

    def end():
        emit("</g>")

    def use(name, x=0, y=0):
        emit(f'<use href="#rr-{name}" x="{x}" y="{y}"/>')

    def paint(color):
        if color.startswith("@"):
            return "url(#rr-" + color[1:] + ")"
        return "#" + color

    def path(color, d, attr=""):
        emit(f'<path fill="{paint(color)}" d="{d}"{attr}/>')

    def rect(color, x, y, w, h, radius=0):
        r = f' rx="{radius}"' if radius else ""
        emit(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}"{r} fill="{paint(color)}"/>'
        )

    def dot(color, x, y, r):
        emit(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{paint(color)}"/>')

    def gradient(name, stops, attrs='x2="0" y2="1"'):
        emit(f'<linearGradient id="rr-{name}" {attrs}>')
        for pos, color in stops:
            emit(f'<stop offset="{pos}%" stop-color="#{color}"/>')
        emit("</linearGradient>")

    def shine(name, color, spread):
        emit(f'<radialGradient id="rr-{name}">')
        emit(
            f'<stop stop-color="#{color}"/><stop offset="{spread}%" stop-color="#{color}" stop-opacity=".45"/>'
        )
        emit(
            f'<stop offset="1" stop-color="#{color}" stop-opacity="0"/></radialGradient>'
        )

    emit("<g><defs>")
    gradient(
        "steel",
        [
            (0, "ffe0c3"),
            (3, "cbc4db"),
            (6, "747698"),
            (10, "c5c3e2"),
            (20, "8f99c1"),
            (57, "827dac"),
            (66, "9e99bf"),
            (78, "696790"),
            (94, "534c7a"),
            (97, "373551"),
            (100, "1b1f3e"),
        ],
    )
    gradient(
        "blue",
        [(0, "72faf3"), (8, "30dcdf"), (44, "23b7d0"), (90, "0579a5"), (100, "0c4770")],
    )
    gradient(
        "gold",
        [
            (0, "ff9958"),
            (6, "fffad0"),
            (14, "ffec96"),
            (55, "ffc371"),
            (95, "f08558"),
            (100, "bb505a"),
        ],
    )
    gradient("roof", [(0, "dea599"), (25, "89819c"), (55, "504d72"), (100, "252743")])
    gradient("glass", [(0, "6274a0"), (32, "35375b"), (80, "1e233d"), (100, "12102c")])
    gradient("belly", [(0, "100f22"), (37, "282745"), (82, "1a182e"), (100, "101023")])
    gradient(
        "cab",
        [(0, "f9c4b0"), (33, "8384aa"), (75, "4d5084"), (100, "28274b")],
        'x2="1" y2=".2"',
    )
    shine("lamp", "fff9cd", 15)
    shine("tail", "ff4132", 21)
    shine("glint", "b5faff", 10)

    # Paired wheelsets with dampers, secondary air spring and gearbox.
    begin("wheel")
    dot("090d1f", 0, 0, 6)
    dot("3f4064", 0, 0, 4.9)
    dot("181833", 0, 0, 4)
    dot("515375", 0, 0, 2.2)
    dot("1f213a", 0, 0, 1.1)
    end()
    begin("bogie")
    use("wheel", 0, 79)
    use("wheel", 30, 79)
    path("101325", "M-8 71H39L35 77H20L18 82H11L9 77H-5Z")
    path("313552", "M-6 72H36L34 75H18L17 80H13L11 75H-5Z")
    path("656388", "M-5 72H35L34 73H-4ZM4 76H11L12 79H9ZM18 79L19 76H26L21 79Z")
    path("211e3f", "M-4 76H4L2 81H-3ZM26 76H34L33 81H28Z")
    path("4c4b71", "M-3 76H3V77H-3ZM27 76H33V77H27ZM12 72L14 76H17L19 72Z")
    end()
    begin("vent")
    path("1a1b35", "M0 12L5 6H45L50 12Z")
    path("@roof", "M2 11L6 6H43L47 11Z")
    path("dbafad", "M5 6H42L37 7H4Z")
    path("303353", "M9 8H23V9H9ZM24 8H38V9H24ZM9 10H23V11H9ZM24 10H38V11H24Z")
    end()
    begin("power")
    path("14182e", "M0 13L4 9H50L56 13ZM15 10L30 5L20 2H24L35 5L20 10ZM8 0H44L41 2H11Z")
    path("f5baac", "M10 0H40V.7H10ZM16 9L28 5L30 5L18 9Z")
    end()
    begin("car")
    path("0d1029", "M2 12H266L267 71H3L0 69V17Z")
    use("vent", 19)
    use("vent", 185)
    path("3d3b66", "M81 10V8H92V10ZM143 12V8H156V12Z")
    path("1b1f3b", "M1 12L5 9H174L177 11H263L267 16H0Z")
    path("@roof", "M1 13L4 11H259L266 15H1Z")
    rect("@steel", 1, 14, 264, 56, 1.5)
    path("f7dac5", "M2 14H203L192 15H1Z")
    rect("9eb1db", 4, 16, 247, 0.6)
    path("52567b", "M2 18H265V20H2Z")
    rect("17182f", 1, 22, 264, 26)
    rect("@glass", 1, 23, 264, 24)
    rect("@blue", 1, 48, 264, 6)
    rect("fccecb", 1, 55, 264, 0.65)
    path("353256", "M1 64H265V65H1ZM1 67H265V68H1Z")
    path("9890b0", "M1 65H265V66H1ZM1 68H265V68.6H1Z")
    rect("11152c", 3, 70, 264, 4)
    rect("@belly", 71, 71, 125, 10)
    path(
        "515074",
        "M74 74H100V75H74ZM105 74H157V75H105ZM168 74H193V75H168ZM105 76H157V77H105Z",
    )
    path("101228", "M101 74H104V82H101ZM160 74H166V80H160ZM178 74H179V80H178Z")
    use("bogie", 27)
    use("bogie", 211)
    end()
    begin("join")
    rect("0f1428", 0, 19, 8, 51)
    path("353350", "M2 20H3V69H2ZM5 20H6V69H5Z")
    rect("15162b", -3, 71, 15, 3)
    end()
    begin("door")
    rect("151631", 0, 21, 26, 45, 1.75)
    rect("747198", 1, 22, 24, 43, 1)
    rect("49496e", 2, 23, 22, 41, 1)
    rect("@blue", 1, 48, 24, 6)
    path("fdd3bf", "M1 22H25V23H1ZM1 55H25V55.6H1Z")
    rect("161631", 12.4, 22, 1.2, 43)
    for x in (2, 14):
        rect("171833", x, 25, 10, 21, 1.3)
        rect("@gold", x + 1, 26, 8, 18.8, 1)
        rect("ffefb6", x + 1, 26.5, 8, 1.3)
    path("d78d72", "M3 32H11V33H3ZM15 32H23V33H15Z")
    path("9f847f", "M5 29H5.8V44H5ZM21 29H21.8V44H21Z")
    path("b3b6cb", "M2 56H3V63H2ZM14 56H15V63H14ZM1 65H25V66H1Z")
    path("ffe5a4", "M11 19H15V20H11Z")
    end()
    begin("pane")
    rect("111229", 0, 24, 42, 22, 1.75)
    rect("@gold", 1, 25, 40, 20, 1.5)
    rect("fffbda", 2, 25.7, 38, 1.25)
    path("dc8160", "M1 30H41V31H1ZM1 40H41V45H1Z")
    path("ae6865", "M8 29H8.8V45H8ZM33 29H33.7V45H33Z")
    path("8c5952", "M14 28V31H13.5V28ZM21 28V31H20.5V28ZM28 28V31H27.5V28Z")
    path("fff4c0", "M12 31H15L14 33H13ZM19 31H22L21 33H20ZM26 31H29L28 33H27Z")
    end()
    begin("sheen")
    path(
        "fff9e8",
        "M2 39L12 25H17L3 44H2ZM8 44L22 25H24L10 44ZM32 44L41 32V38L36 44Z",
        ' opacity=".19"',
    )
    rect("383147", 20.35, 25, 1.3, 20)
    rect("f5b77e", 20, 25, 0.4, 20)
    end()

    # Compact portraits kept inside the window sills.
    for name, color, silhouette in [
        (
            "strap",
            "352944",
            "M-3 0L-3-9Q-3-11-1-11Q-4-16 0-16Q4-16 2-11L4-10 6-15 7-15 5-7 3-8 3 0Z",
        ),
        (
            "book",
            "443050",
            "M-3 0V-8L-1-10Q-4-14-1-15Q3-16 3-12L2-10 4-7 6-9 7-7 4-4 2-5 2 0Z",
        ),
        ("seat", "382b48", "M-4 0Q-4-5-1-5Q-4-11 0-11Q4-11 2-6Q5-5 5 0Z"),
        ("hair", "271f3a", "M-4 0L-3-8Q-2-12 0-12Q3-12 3-8L3-6 5-5 6 0Z"),
        ("hood", "352944", "M-3 0V-8Q-4-10-2-11Q-4-16 0-16Q3-16 3-12L2-10 4-8 4 0Z"),
        ("bag", "704051", "M-4 0L-4-7-2-10Q-4-15 0-15Q4-15 2-10L4-8 4 0Z"),
    ]:
        begin(name)
        path(color, silhouette)
        end()
    begin("midend")
    path("11132c", "M263 11H289Q292 11 292 16V74H263Z")
    rect("@steel", 263, 14, 27, 56)
    rect("52567b", 263, 18, 27, 2)
    rect("fccecb", 263, 55, 27, 0.65)
    rect("@glass", 263, 22, 27, 26)
    rect("@blue", 263, 48, 27, 6)
    rect("171833", 266, 25, 19, 21, 1)
    rect("@gold", 267, 26, 17, 19, 1)
    use("seat", 272, 45)
    use("hair", 279, 45)
    rect("27213c", 286, 17, 1, 51)
    path("c5c2d7", "M265 65H285V65.6H265ZM265 68H285V68.6H265Z")
    path("343656", "M265 64H290V65H265ZM265 67H290V68H265Z")
    end()
    begin("endcap")
    path("101632", "M263 11H272Q281 12 283 21L291 49Q293 56 291 65L287 73 280 78H263Z")
    path("@cab", "M263 14H273Q280 15 282 23L290 49 288 65 283 70H263Z")
    path("@glass", "M263 22H281L290 49H263Z")
    path("e3bfd2", "M263 18H274L276 19H263Z")
    path("14182e", "M278 21L282 22L291 49H286Z")
    path("564f80", "M279 26L281 24 287 43 284 36Z")
    path("ffa98c", "M281 23L287 40 284 36Z")
    path("@blue", "M263 48H281L290 45 292 53 286 61 264 54Z")
    rect("131532", 264, 23, 13, 24, 2)
    rect("@gold", 265, 24, 11, 21, 1.7)
    path(
        "302747",
        "M265 44V39L267 37Q266 33 270 33L274 35 272 36 272 38 275 43H276V45H265Z",
    )
    path("fffde9", "M265 36L273 24H276L265 40Z", ' opacity=".45"')
    path("313253", "M263 64H277L282 70H263ZM267 71H288L284 79H275Z")
    path("7d7da3", "M267 71H287L283 73H272Z")
    path("ffb3a0", "M265 55L280 59 278 60Z")
    path("1e203e", "M276 50L292 49 290 57 283 61Z")
    path("ffcdc3", "M264 14H273Q280 14 282 23L278 18 272 16H264Z")
    end()
    emit("</defs>")
    crowd = [
        [("hair", 7), ("seat", 16), ("bag", 26), ("book", 33)],
        [("strap", 6), ("seat", 16), ("hair", 32)],
        [("seat", 8), ("hair", 15), ("hood", 25), ("seat", 34)],
        [("bag", 6), ("book", 11), ("seat", 28)],
        [("seat", 9), ("seat", 16), ("hair", 26), ("hair", 34)],
        [("hair", 6), ("hood", 15), ("strap", 28)],
    ]
    for i in range(4):
        if i:
            use("join", i * 300 - 8)
        if not i:
            emit('<g transform="translate(292 0) scale(-1 1)">')
        else:
            emit(f'<g transform="translate({i * 300} 0)">')
        use("car")
        use("endcap" if i in (0, 3) else "midend")
        if i in (1, 2):
            use("power", 98)
        rect("181931", 4, 25, 16, 21, 1)
        rect("@gold", 5, 26, 14, 19, 1)
        use("hair" if i % 2 else "seat", 11, 45)
        for j in range(4):
            x = 23 + j * 70
            use("door", x)
            if (i + j) % 4:
                use(["hood", "hair", "seat", "bag"][(i + 2 * j) % 4], x + 7, 44.8)
            if (i - j) % 3:
                use("seat" if j % 2 else "hood", x + 19, 44.8)
        for j in range(3):
            x = 50 + j * 70
            use("pane", x)
            for name, dx in crowd[(i * 3 + j + i // 2) % 6]:
                use(name, x + dx, 45)
            use("sheen", x)
        path(
            "ffd3be",
            "M51 56L113 16H126L67 56ZM164 54L227 14H232L172 54Z",
            ' opacity=".09"',
        )
        path("dcd7e8", "M50 56H91V56.7H50ZM120 56H161V56.7H120ZM190 56H231V56.7H190Z")
        path("333650", "M53 58H63V60H53ZM66 58H67V60H66ZM201 58H211V59H201Z")
        path("ffc9aa", "M10 14H62L13 15ZM92 14H174L166 15H101Z")
        path("151733", "M124 16H157V21H124Z")
        path("ffad67", "M127 17H137V19H127ZM139 17H142V19H139ZM144 17H153V19H144Z")
        if i == 3:
            path("fffbc7", "M280 53L291 51 290 55 284 56Z")
            dot("@lamp", 289, 53, 17)
            path("ffffe8", "M277 53H315L288 54Z")
            dot("@glint", 281, 22, 7)
        if not i:
            rect("ff332e", 283, 52, 7, 3, 1)
            dot("@tail", 286, 53, 13)
            rect("fff0ce", 285, 52, 4, 1)
        end()
    end()
    return "".join(parts)
