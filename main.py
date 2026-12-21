# Copyright (c) 2026 rb-f
# The code used for generating The Zoo of Numbers Gen 7 characters are
# licensed under the MIT license. You may use the code for any purpose,
# as long as the copyright notice is included in your derivative.
#
# Official The Zoo of Numbers Gen 7 characters are licensed under
# CC BY-4.0. Official The Zoo of Numbers characters have an SVG
# comment stating that it's an official character. The licensing for
# unofficial characters may vary.
#
# Dependencies:
# - drawsvg (python3 -m pip install "drawsvg[all]", MIT-licensed)
# - svgpathtools (python3 -m pip install svgpathtools, MIT-licensed) 

try:
    import drawsvg as draw
    from svgpathtools import parse_path as pp
except:
    print("Dependencies not installed. Install them with:")
    print("- python3 -m pip install \"drawsvg[all]\"")
    print("- python3 -m pip install svgpathtools")
    input("")
    exit()

# SPECIES CHECKLIST (Done)
#
# [X] bear      [X] dragon    [X] lion      [X] raccoon  
# [X] camel     [X] elephant  [X] mouse     [X] skunk    
# [X] cat       [X] fox       [X] otter     [X] squirrel 
# [X] deer      [X] giraffe   [X] porcupine [X] tiger    
# [X] dog       [X] kangaroo  [X] rabbit    [X] wolf     

def generate_zoo_character(opts):
    LOOKS = {
        "bodyColor": "#e09020",
          # The primary color of the body.
        
        "bodyColor2": "#f0d070",
          # The secondary color of the body.
        
        "clothColor": "#00af60",
          # The color of the character's clothes.
        
        "nose": "line",
          # Nose shape (can be none, ellipse, circle, line, point, trunk)
        
        "tail": "demon",
          # Tail shape (can be none, thick, tuft, fox, bushy, skunk, puff, short, long, long2, striped, mouse, spiky, demon)
        
        "ear": "triangle",
          # Ear shape (can be none, triangle, triangle2, circle, tall, lens, medium, large)

        "head": "none",
          # Head/face shape and marking (can be none, dual, dual2, tiger, skunk, raccoon, cat, otter)

        "mouth": "none",
          # Mouth type (can be none, buck, saber)

        "supplements": "dragon",
          # Supplementary properties/elements (can be none, pouch, antlers, tall, hump, mane, dragon)
          # Note: Tall only works properly for nose: line, ear: lens, head: dual, mouth: none

        "label": "1",
          # The number to display on shirt.

        "female": False,
          # Makes it female, does some changes like eyelashes, kangaroos' pouches, etc.    
        
        "official": True
          # Whether it's an official The Zoo of Numbers character. Do not set it to True unless accepted by the owner.
    }
    
    DEFAULT_HORN = "#fdfdc0"
    
    GLYPHS = {
        "0": "M 8 0 C 12.5 0 16 3 16 12 S 12.5 24 8 24 C 3.5 24 0 21 0 12 S 3.5 0 8 0 Z M 8 3 C 5 3 4 5 4 12 S 5 21 8 21 C 11 21 12 19 12 12 S 11 3 8 3 Z",
        "1": "M 10 0 V 21 H 16 V 24 H 0 V 21 H 6 V 7 L 3 10 V 6 L 9 0 H 10 Z",
        "2": "M 4 7 C 4 3.5 6 3 8 3 S 12 3.5 12 7 S 8 17 0 24 H 16 V 21 H 7 C 11 17 16 12 16 6 S 10 0 8 0 S 0 0 0 7 H 4 Z",
        "3": "M 4 7 C 4 3.5 6 3 8 3 C 10 3 12 4 12 7 C 12 10 7.5 11 6 11 V 13 C 7.5 13 12 14 12 17 C 12 20 10 21 8 21 C 6 21 4 20.5 4 17 H 0 C 0 20 3 24 8 24 S 16 21 16 18 S 16 13 12 12 C 16 11 16 9 16 6 C 16 3 13 0 8 0 C 3 0 0 4 0 7 H 4 Z",
        "4": "M 9 0 H 13 L 4 15 H 10 V 11 H 14 V 15 H 16 V 18 H 14 V 24 H 10 V 18 H 0 V 15 L 10 0 Z",
        "5": "M 0 0 H 16 V 3 H 4 V 10.5 C 8 8 16 9 16 18 C 16 22 12 24 8 24 S 0 22 0 17 H 4 C 4 20 6 21 8 21 S 12 20 12 17 S 9 10.5 4 14 H 0 V 0 Z",
        "6": "M 8 8 C 13 8 16 11 16 16 S 13 24 8 24 S 0 21 0 16 S 2 8 10 0 H 15 L 8 8 Z M 8 11 C 5.5 11 4 13.5 4 16 S 5.5 21 8 21 S 12 18.5 12 16 S 10.5 11 8 11 Z",
        "7": "M 0 0 H 16 L 8 24 H 4 L 11 4 H 0 V 0 Z",
        "8": "M 8 0 C 13 0 16 2.5 16 7 S 11 12 12 12 C 13 12 16 14.5 16 18 S 13 24 8 24 S 0 20.5 0 17 S 5 12 4 12 C 3 12 0 9.5 0 6 S 3 0 8 0 Z M 8 3 C 6 3 4 3.5 4 6.5 S 6 10 8 10 S 12 8.5 12 6.5 S 10 3 8 3 Z M 8 14 C 6 14 4 14.5 4 17.5 S 6 21 8 21 S 12 19.5 12 17.5 S 10 14 8 14 Z",
        "9": "M 8 16 C 3 16 0 13 0 8 S 3 0 8 0 S 16 3 16 8 S 14 16 6 24 H 1 L 8 16 Z M 8 13 C 10.5 13 12 11.5 12 8 S 10.5 3 8 3 S 4 5.5 4 8 S 5.5 13 8 13 Z",
        
        # 4, 10.5
    } # glyph data for numbers, top-left is 0, 0 and size is 16 x 24

    # The Zoo of Numbers character size: 300 x 440
    d = draw.Drawing(300, 440, origin=(0, 0))

    eyeL = draw.Circle(138, 163 - (50 if LOOKS["supplements"] == "tall" else 0), 24, fill="#ffffff", stroke="#000000", stroke_width=1)
    eyeLP = draw.Circle(138, 163 - (50 if LOOKS["supplements"] == "tall" else 0), 12, fill="#000000", stroke="#000000", stroke_width=1)

    eyeR = draw.Circle(188, 163 - (50 if LOOKS["supplements"] == "tall" else 0), 24, fill="#ffffff", stroke="#000000", stroke_width=1)
    eyeRP = draw.Circle(188, 163 - (50 if LOOKS["supplements"] == "tall" else 0), 12, fill="#000000", stroke="#000000", stroke_width=1)

    if LOOKS["female"]:
        eyeLL = draw.Path(d="M 114 113 L 104 93 L 124 103 Z" if LOOKS["supplements"] == "tall" else "M 114 163 L 104 143 L 124 153 Z", fill="#000000", stroke="#000000", stroke_width=1)
        eyeRL = draw.Path(d="M 212 113 L 222 93 L 202 103 Z" if LOOKS["supplements"] == "tall" else "M 212 163 L 222 143 L 202 153 Z", fill="#000000", stroke="#000000", stroke_width=1)
    else:
        eyeLL = None
        eyeRL = None

    mouth = draw.Path(d="M 112 154 C 116 163 130 178 152 164" if LOOKS["supplements"] == "tall" else "M 112 204 C 116 213 130 228 152 214", fill="transparent", stroke="#000000", stroke_width=1)
    
    if LOOKS["mouth"] == "buck":
        mouthE = draw.Path(d="M 120 214 Q 130 221 135 220 L 133 230 118 225 Z", fill="#ffffff", stroke="#000000", stroke_width=1)
    elif LOOKS["mouth"] == "saber":
        mouthE = draw.Path(d="M 120 214 L 118 230 L 127 218", fill="#ffffff", stroke="#000000", stroke_width=1)
    else:
        mouthE = None

    # Tail
    tail = draw.Group()
    if (LOOKS["tail"] == "thick" or LOOKS["tail"] == "fox" or LOOKS["tail"] == "skunk" or LOOKS["tail"] == "striped"):
        tail.append(draw.Path(d="M 120 350 Q 65 350 40 280 Q 105 275 120 330 Z", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
        if (LOOKS["tail"] == "fox"):
            tail.append(draw.Path(d="M 40 280 Q 55 278 66 281 L 50 303 Q 42 287 40 280 Z", fill=LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))
        if (LOOKS["tail"] == "skunk"):
            tail.append(draw.Path(d="M 120 330 Q 105 275 40 280 L 120 340 Z", fill=LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))
        if (LOOKS["tail"] == "striped"):
            tail.append(draw.Path(d="M 67 281 L 53 309 L 60 319 L 77 283 Z", fill="#00000080", stroke="#000000", stroke_width=1))
            tail.append(draw.Path(d="M 90 289 L 70 330 L 80 338 L 99 295 Z", fill="#00000080", stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "bushy"):
        tail.append(draw.Path(d="M 120 330 C 130 260 80 230 45 240 S 5 310 40 325 S 55 275 120 350", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "spiky"):
        tail.append(draw.Path(d="M 120 240 L 70 278 L 110 270 L 72 309 L 105 300 L 75 332 L 100 330 L 77 360 L 120 345", fill=LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "long" or LOOKS["tail"] == "mouse"):
        tail.append(draw.Path(d="M 115 350 Q 40 320 65 255 Q 70 290 115 335", fill=("#f8e0f8" if LOOKS["tail"] == "mouse" else LOOKS["bodyColor"]), stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "short"):
        tail.append(draw.Path(d="M 115 350 Q 80 355 70 320 Q 96 340 115 325", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "long2"):
        tail.append(draw.Path(d="M 140 350 Q 90 430 35 415 Q 65 400 115 350", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "demon"):
        tail.append(draw.Path(d="M 140 350 Q 90 380 56 372 Q 75 398 35 368 Q 75 340 56 365 Q 65 370 115 350", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "tuft" or LOOKS["tail"] == "tuft2"):
        tail.append(draw.Path(d="M 140 350 Q 90 380 35 365 Q 65 370 115 350", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
        tail.append(draw.Path(d="M 40 355 Q 30 345 35 365 Q 25 378 42 370 Q 48 380 48 367 Q 55 352 40 355 Z", fill=LOOKS["bodyColor2"] if LOOKS["tail"] == "tuft2" else "#000000", stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "puff"):
        tail.append(draw.Circle(108, 350, 18, fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
    else:
        tail = None

    # Nose
    if (LOOKS["nose"] == "ellipse"):
        nose = draw.Ellipse(163, 195, 12, 6, fill="#000000", stroke="#000000", stroke_width=1)
    elif (LOOKS["nose"] == "circle"):
        nose = draw.Ellipse(163, 195, 12, 12, fill="#000000", stroke="#000000", stroke_width=1)
    elif (LOOKS["nose"] == "line"):
        nose = draw.Line(156, 190 - (50 if LOOKS["supplements"] == "tall" else 0), 170, 190 - (50 if LOOKS["supplements"] == "tall" else 0), stroke="#000000", stroke_width=1)
    elif (LOOKS["nose"] == "trunk"):
        nose = draw.Group()
        if (not LOOKS["female"]):
            nose.append(draw.Path(d="M 175 190 L 200 186 L 175 202", fill=DEFAULT_HORN, stroke="#000000", stroke_width=1)) # elephant tusks
        nose.append(draw.Path(d="M 160 185 Q 205 195 250 185 L 240 195 L 250 201 Q 205 211 160 201", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
        if (not LOOKS["female"]):
            nose.append(draw.Path(d="M 145 190 L 170 186 L 145 202", fill=DEFAULT_HORN, stroke="#000000", stroke_width=1)) # elephant tusks
    elif (LOOKS["nose"] == "point"):
        nose = draw.Path(d="M 222 175 L 242 175 Q 240 190 232 200 Z", fill="#000000", stroke="#000000", stroke_width=1)
    else:
        nose = None

    # Ear
    if (LOOKS["ear"] == "triangle"):
        earL = draw.Path(d="M 90 145 L 90 75 L 160 145", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
        earR = draw.Path(d="M 210 145 L 210 75 L 140 145", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
    elif (LOOKS["ear"] == "triangle2"):
        earL = draw.Path(d="M 90 145 L 90 48 L 160 145", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
        earR = draw.Path(d="M 210 145 L 210 48 L 140 145", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
    elif (LOOKS["ear"] == "lens"):
        earL = draw.Path(d="M 95 80 Q 80 75 70 45 Q 140 45 105 85" if LOOKS["supplements"] == "tall" else "M 95 130 Q 80 125 70 95 Q 140 95 105 135", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
        earR = draw.Path(d="M 205 80 Q 220 75 230 45 Q 160 45 195 85" if LOOKS["supplements"] == "tall" else "M 205 130 Q 220 125 230 95 Q 160 95 195 135", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
    elif (LOOKS["ear"] == "circle"):
        earL = draw.Circle(100, 110, 27, fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
        earR = draw.Circle(200, 110, 27, fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
    elif (LOOKS["ear"] == "tall"):
        earL = draw.Path(d="M 120 145 C 90 35 110 25 125 35 S 125 80 145 145", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
        earR = draw.Path(d="M 180 145 C 210 35 190 25 175 35 S 175 80 155 145", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
    elif (LOOKS["ear"] == "medium"):
        earL = draw.Circle(100, 105, 36, fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
        earR = draw.Circle(200, 105, 36, fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
    elif (LOOKS["ear"] == "large"):
        earL = draw.Circle(70, 135, 49, fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
        earR = draw.Circle(230, 135, 49, fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
    else:
        earL = None
        earR = None

    if (LOOKS["supplements"] == "antlers" and not LOOKS["female"]):
        horn = draw.Group()
        horn.append(draw.Path(d="M 165 115 L 168 85 L 190 90 L 170 75 L 170 65 L 180 40 L 166 55 L 152 35 L 162 65 L 155 115", fill=DEFAULT_HORN, stroke="#000000", stroke_width=1))
        horn.append(draw.Path(d="M 135 115 L 132 85 L 110 90 L 130 75 L 130 65 L 120 40 L 134 55 L 148 35 L 138 65 L 145 115", fill=DEFAULT_HORN, stroke="#000000", stroke_width=1))
    elif (LOOKS["supplements"] == "dragon"):
        horn = draw.Group()
        horn.append(draw.Path(d="M 170 115 L 170 60 L 152 115", fill=DEFAULT_HORN, stroke="#000000", stroke_width=1))
        horn.append(draw.Path(d="M 130 115 L 130 60 L 148 115", fill=DEFAULT_HORN, stroke="#000000", stroke_width=1))
    elif (LOOKS["supplements"] == "tall"):
        horn = draw.Group()
        horn.append(draw.Path(d="M 165 65 L 165 30 L 155 30 L 155 65", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
        horn.append(draw.Circle(160, 30, 9, fill="#000000", stroke="#000000", stroke_width=1))
        horn.append(draw.Path(d="M 135 65 L 135 30 L 145 30 L 145 65", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
        horn.append(draw.Circle(140, 30, 9, fill="#000000", stroke="#000000", stroke_width=1))
    else:
        horn = None

    # Head
    head = draw.Group()
    if (LOOKS["supplements"] == "mane" and not LOOKS["female"]):
        head.append(draw.Path(d="M 115 247 Q 150 295 185 247 Q 244 250 228 193 Q 267 148 213 125 Q 202 67 150 95 Q 98 67 87 125 Q 33 148 72 193 Q 56 250 115 247 Z", fill=LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))        
    if (LOOKS["head"] == "cat" or LOOKS["head"] == "otter"):
        head.append(draw.Line(210, 190, 240, 180, stroke="#000000", stroke_width=1))        
        head.append(draw.Line(208, 200, 240, 200, stroke="#000000", stroke_width=1))        
        head.append(draw.Line(206, 210, 240, 220, stroke="#000000", stroke_width=1))        
    head.append(draw.Circle(150, 175 - (50 if LOOKS["supplements"] == "tall" else 0), 72, fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
    if (LOOKS["head"] == "dual" or LOOKS["head"] == "dual2" or LOOKS["head"] == "skunk" or LOOKS["head"] == "raccoon" or LOOKS["head"] == "tiger" or LOOKS["head"] == "cat"):
        if (LOOKS["head"] == "raccoon"):
            head.append(draw.Circle(122.5, 165, 17.5, fill="#00000080", stroke="#000000", stroke_width=1))        
            head.append(draw.Circle(202.5, 165, 17.5, fill="#00000080", stroke="#000000", stroke_width=1))

        if (LOOKS["nose"] == "point"):
            head.append(draw.Path(d="M 78 175 C 78 271 222 271 242 175 Z", fill=LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))
        else:
            head.append(draw.Path(d="M 78 125 C 78 221 222 221 222 125 Z" if LOOKS["supplements"] == "tall" else "M 78 175 C 78 271 222 271 222 175 Z", fill=LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))
        
        if (LOOKS["head"] == "skunk"):
            head.append(draw.Path(d="M 158 118 Q 165 130 160 142 Q 153 130 158 118 Z", fill=LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))        
            head.append(draw.Path(d="M 115 112 L 185 112 C 165 100 135 100 115 112 Z", fill=LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))        
        elif (LOOKS["head"] == "tiger"):
            head.append(draw.Path(d="M 141 104 L 162 140 L 164 105 Q 153 102 141 104 Z", fill="#00000080", stroke="#000000", stroke_width=1))        
            head.append(draw.Path(d="M 168 106 L 170 135 L 186 113 Q 174 107 168 106 Z", fill="#00000080", stroke="#000000", stroke_width=1))        
            head.append(draw.Path(d="M 132 106 L 150 135 L 114 113 Q 126 107 132 106 Z", fill="#00000080", stroke="#000000", stroke_width=1))        
        elif (LOOKS["head"] == "cat"):
            head.append(draw.Line(90, 190, 60, 180, stroke="#000000", stroke_width=1))        
            head.append(draw.Line(92, 200, 60, 200, stroke="#000000", stroke_width=1))        
            head.append(draw.Line(94, 210, 60, 220, stroke="#000000", stroke_width=1))        
        elif (LOOKS["head"] == "dual2"):
            head.append(draw.Path(d="M 80 185 L 65 195 L 85 205 L 75 218 L 100 224", fill=LOOKS["bodyColor2"], stroke="#000000", stroke_width=1)) 
    else:
        if (LOOKS["nose"] == "point"):
            head.append(draw.Path(d="M 78 175 C 78 271 222 271 242 175 L 216 175", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
        if (LOOKS["head"] == "otter"):
            head.append(draw.Line(90, 190, 60, 180, stroke="#000000", stroke_width=1))        
            head.append(draw.Line(92, 200, 60, 200, stroke="#000000", stroke_width=1))        
            head.append(draw.Line(94, 210, 60, 220, stroke="#000000", stroke_width=1))        
        
    # Wing for Dragons <- ^o..o^
    if (LOOKS["supplements"] == "dragon"):
        wingL = draw.Path(d="M 120 250 Q 60 250 25 240 Q 16 260 35 290 Q 50 270 65 295 Q 80 270 96 292 Q 100 270 120 275", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
        wingR = draw.Path(d="M 180 250 Q 240 250 275 240 Q 284 260 265 290 Q 250 270 235 295 Q 220 270 204 292 Q 200 270 180 275", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
    else:
        wingL = None
        wingR = None

    # Body
    body = draw.Group()
    if (LOOKS["supplements"] == "hump"):
        body.append(draw.Circle(120, 300, 50, fill=LOOKS["clothColor"], stroke="#000000", stroke_width=1))
    body.append(draw.Rectangle(115, 225, 70, 135, fill=LOOKS["clothColor"], stroke="#000000", stroke_width=1))
    if (LOOKS["supplements"] == "pouch" and LOOKS["female"]):
        body.append(draw.Path(d="M 125 325 C 130 360 170 360 175 325 Z", fill=LOOKS["clothColor"], stroke="#000000", stroke_width=1))        

    if (LOOKS["supplements"] == "tall"):
        neck = draw.Rectangle(132, 175, 36, 50, fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
    else:
        neck = None
        
    # Body Labels
    label = draw.Group()
    label.append(draw.Path(pp(GLYPHS["9"]).translated(145 + 280j).d(), fill="#000000")) # DON'T FORGET TO CHANGE THIS!!

    # Left Arm
    armPath = pp("M 3 0 L 0 100 L 20 100 L 17 0")
    armPath = armPath.rotated(10, origin=0).translated(115 + 255j)
    armLA = draw.Path(d=armPath.d(), fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
    armPath = pp("M 2 -2 L -3 60 L 23 60 L 18 -2")
    armPath = armPath.rotated(10, origin=0).translated(115 + 255j)
    armLB = draw.Path(d=armPath.d(), fill=LOOKS["clothColor"], stroke="#000000", stroke_width=1)
    armL = draw.Group()
    armL.append(armLA)
    armL.append(armLB)

    # Right Arm
    armPath = pp("M 3 0 L 0 100 L 20 100 L 17 0")
    armPath = armPath.rotated(-10, origin=0).translated(167 + 255j)
    armRA = draw.Path(d=armPath.d(), fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
    armPath = pp("M 2 -2 L -3 60 L 23 60 L 18 -2")
    armPath = armPath.rotated(-10, origin=0).translated(167 + 255j)
    armRB = draw.Path(d=armPath.d(), fill=LOOKS["clothColor"], stroke="#000000", stroke_width=1)
    armR = draw.Group()
    armR.append(armRA)
    armR.append(armRB)

    legL = draw.Group()
    legL.append(draw.Path(d="M 128 340 L 125 440 L 145 440 L 142 340", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
    # legL.append(draw.Path(d="M 125 420 Q 175 410 165 440 L 125 440 Z", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
    legR = draw.Group()
    legR.append(draw.Path(d="M 172 340 L 175 440 L 155 440 L 158 340", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
    # legR.append(draw.Path(d="M 155 420 Q 205 410 195 440 L 155 440 Z", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))

    d.append(draw.Raw("<!-- The Zoo of Numbers Gen 7 Character -->"))
    if LOOKS["official"]:
        d.append(draw.Raw("<!-- This is an official The Zoo of Numbers character, licensed under CC BY-4.0 -->"))
        d.append(draw.Raw("<!-- A copy of CC BY-4.0 is available here: https://creativecommons.org/licenses/by/4.0/ -->"))
    d.append(tail)
    d.append(legR)
    d.append(legL)
    if LOOKS["supplements"] == "dragon":
        d.append(wingR)    
    d.append(armR)
    if LOOKS["ear"] != "none":
        d.append(earL)    
        d.append(earR)    
    if LOOKS["supplements"] == "tall":
        d.append(neck)    
    if LOOKS["supplements"] == "dragon":
        d.append(wingL)    
    d.append(body)
    d.append(label)
    d.append(armL)
    d.append(head)
    d.append(horn)
    d.append(mouth)
    d.append(mouthE)
    d.append(eyeRL)
    d.append(eyeR)
    if LOOKS["nose"] != "none":
        d.append(nose)    
    d.append(eyeRP)
    d.append(eyeLL)
    d.append(eyeL)
    d.append(eyeLP)

    # Save final character
    d.save_svg('character_1.svg')
    print("Done")

if __name__ == "__main__": # Ensuring imports won't trigger it.
    generate_zoo_character(None) # under development: None