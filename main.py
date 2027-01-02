# Copyright (c) 2027 rb-f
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

import sys
import time
from pathlib import Path
try:
    import drawsvg as draw
    from svgpathtools import parse_path as pp
except:
    print("Dependencies not installed. Install them with:")
    print("- python3 -m pip install \"drawsvg[all]\"")
    print("- python3 -m pip install svgpathtools")
    input("")
    sys.exit()
    
# some necessary functions

def is_dark(hexa):
    a = hexa.removeprefix("#")
    b = int(a, 16)
    return ((b & 0x0000ff) + ((b & 0x00ff00) >> 8) + ((b & 0xff0000) >> 16)) < 153

def hex_to_int(hexa):
    a = hexa.removeprefix("#")
    return int(a, 16)

def int_to_hex(dec):
    return "#" + hex(dec).removeprefix("0x").zfill(6)

# generator necessary functions

def evil(n):
    '''
    True if evil, False if odious
    '''
    return bin(n).count("1") % 2 == 0

def has_cap(n):
    '''
    True if the character should have a cap, False if not.
    '''
    if (n == 0):
        return False
    elif (n % 10 == 0):
        return True
    elif (n in [7, 10, 26, 41, 75]):
        return True
    return evil(n)

def get_zoo_gender(n):
    '''
    Get the gender of a The Zoo of Numbers character.
    0 = male
    1 = female
    '''
    if (n < 10):
        return [0, 0, 1, 0, 1, 0, 1, 0, 0, 1][n]
    elif (n in [26, 41, 75]):
        return 0
    elif (n % 10 == 0 and n < 100):
        return 0
    elif (n % 10 == 0):
        return get_zoo_gender(n // 10)
    else:
        return ((get_zoo_gender(n // 10) + evil(n)) % 2)
        
def get_zoo_species(n):
    '''
    Get the species of a The Zoo of Numbers character, in between 0 and 19.
    '''
    if (n < 10):
        return [19, 2, 14, 18, 17, 6, 7, 5, 0, 8][n]
    elif (n in [26, 41]):
        return 3
    elif (n == 75):
        return 14
    elif (n == 10):
        return 5
    elif (n % 10 == 0):
        return get_zoo_species(n // 10)
    else:
        return (((get_zoo_species(n // 10) * 7) + (get_zoo_species(n % 10) * 3) + (evil(n) * 11)) % 20)

def brighten(hexa):
    '''
    Used for brightening dark shirt colors, ensuring they're not too dark.
    '''
    a = hexa.removeprefix("#")
    b = int(a, 16)
    return int_to_hex(((1 * max((b & 0x0000ff), 16)) + (256 * max((b & 0x00ff00) >> 8, 16)) + (65536 * max((b & 0xff0000) >> 16, 16))))

def get_shirt_color(n):
    '''
    Get the shirt color of a The Zoo of Numbers character, returns an int between 0 to 16777215.
    
    Use int_to_hex to convert integers into hex color codes.
    '''
    if (n == 0):
        return 16777215
    if (n in [7, 10, 26, 41, 75]):
        return 6720767
    if (n % 10 == 0 and n >= 100):
        return get_shirt_color(n // 10)
    return ((get_shirt_color(n // 10) * 7) + (5263113 * (n ** 2))) % 16777216

def get_skin_color(n):
    '''
    Get a tuple:
        0 - Raw skin color of a The Zoo of Numbers character, returns an int between 0 to 16777215.
        1 - Whether it's solid or not.
    
    Use int_to_hex to convert integers into hex color codes.
    '''
    if (n == 0):
        return (13684944, False)
    if (n == 26):
        return (642865, False)
    if (n == 75):
        return (7912159, False)
    if (n % 34 == 0 or n in [21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181, 6765, 10946, 17711, 28657, 46368, 75025, 29, 47, 76, 123, 199, 322, 521, 843, 1364, 2207, 3571, 5778, 9349, 15127, 24476, 39603, 64079]):
        return (0xf5cf11, True)
    elif (n % 41 == 0 or n in [41, 99, 239, 577, 1393, 3363, 8119, 19601, 47321]):
        return (0xb8b8b8, True)
    if (n % 10 == 0 and n >= 100):
        return get_skin_color(n // 10)
    return (((get_skin_color(n // 10)[0] * 7) + (15727310 * (n ** 3))) % 16777216, False)

# SPECIES NUMBERS
#
# [ 0] bear      [ 5] dragon    [10] lion      [15] raccoon  
# [ 1] camel     [ 6] elephant  [11] mouse     [16] skunk    
# [ 2] cat       [ 7] fox       [12] otter     [17] squirrel 
# [ 3] deer      [ 8] giraffe   [13] porcupine [18] tiger    
# [ 4] dog       [ 9] kangaroo  [14] rabbit    [19] wolf     

def generate_zoo_character(**kwargs):
    '''
    Programmatically make a The Zoo of Numbers Gen 7 character, either official or unofficial. All arguments are required.
    
    Arguments:
    - primary_color: Body Primary Color in Hex
    - secondary_color: Body Secondary Color in Hex
    - cloth_color: Character' Clothes Color in Hex
    - nose: Nose Type
        - none, ellipse, circle, line, point, trunk
    - tail: Tail Type
        - none, thick, tuft, tuft2, fox, bushy, skunk, puff, short, long, long2, striped, mouse, spiky, demon
    - ear: Ear Type
        - none, triangle, triangle2, circle, tall, lens, medium, large
    - head: Head Type/Marking
        - none, dual, dual2, tiger, skunk, raccoon, cat, otter, hairy
    - mouth: Mouth Supplements
        - none, buck, saber
    - supplements: Supplementary Elements
        - none, pouch, antlers, tall, hump, mane, dragon
        - Note: Tall only works properly for nose: line, ear: lens, head: dual, mouth: none
    - label: Number to draw
    - female: If True then the character is female
    - cap: If True then the character has a cap (headwear)
    - official: Whether it's an official The Zoo of Numbers character
        - Unofficial characters should not have this turned on.
    '''
    LOOKS = {
        "bodyColor": kwargs["primary_color"],
          # The primary color of the body.
        
        "bodyColor2": kwargs["secondary_color"],
          # The secondary color of the body.
        
        "clothColor": kwargs["cloth_color"],
          # The color of the character's clothes.
        
        "nose": kwargs["nose"],
          # Nose shape (can be none, ellipse, circle, line, point, trunk)
        
        "tail": kwargs["tail"],
          # Tail shape (can be none, thick, tuft, tuft2, fox, bushy, skunk, puff, short, long, long2, striped, mouse, spiky, demon)
        
        "ear": kwargs["ear"],
          # Ear shape (can be none, triangle, triangle2, circle, tall, lens, medium, large)

        "head": kwargs["head"],
          # Head/face shape and marking (can be none, dual, dual2, tiger, skunk, raccoon, cat, otter, hairy)

        "mouth": kwargs["mouth"],
          # Mouth type (can be none, buck, saber)

        "supplements": kwargs["supplements"],
          # Supplementary properties/elements (can be none, pouch, antlers, tall, hump, mane, dragon)
          # Note: Tall only works properly for nose: line, ear: lens, head: dual, mouth: none

        "label": kwargs["label"],
          # The number to display on shirt.

        "female": kwargs["female"],
          # Makes it female, does some changes like eyelashes, kangaroos' pouches, etc.    
        
        "cap": kwargs["cap"],
          # If True then the character will have a cap with the same color as the shirt.    
        
        "solid": kwargs["solid"],
          # If True then the character will have a solid color body.    
        
        "official": kwargs["official"]
          # Whether it's an official The Zoo of Numbers character. Do not set it to True unless accepted by the owner.
    }
    
    SOLID = LOOKS["solid"]

    DEFAULT_HORN = LOOKS["bodyColor"] if SOLID else "#fdfdc0"    
    
    GLYPHS = {
        "0": "M 8 0 C 12.5 0 16 3 16 12 S 12.5 24 8 24 C 3.5 24 0 21 0 12 S 3.5 0 8 0 Z M 8 3 C 5 3 4 5 4 12 S 5 21 8 21 C 11 21 12 19 12 12 S 11 3 8 3 Z",
        "1": "M 10 0 V 21 H 16 V 24 H 0 V 21 H 6 V 7 L 3 10 V 6 L 9 0 H 10 Z",
        "2": "M 4 7 C 4 3.5 6 3 8 3 S 12 3.5 12 7 S 8 17 0 24 H 16 V 21 H 7 C 11 17 16 12 16 6 S 10 0 8 0 S 0 0 0 7 H 4 Z",
        "3": "M 4 7 C 4 3.5 6 3 8 3 C 10 3 12 4 12 7 C 12 10 7.5 11 6 11 V 13 C 7.5 13 12 14 12 17 C 12 20 10 21 8 21 C 6 21 4 20.5 4 17 H 0 C 0 20 3 24 8 24 S 16 21 16 18 S 16 13 12 12 C 16 11 16 9 16 6 C 16 3 13 0 8 0 C 3 0 0 4 0 7 H 4 Z",
        "4": "M 9 0 H 13 L 4 15 H 10 V 11 H 14 V 15 H 16 V 18 H 14 V 24 H 10 V 18 H 0 V 15 L 9 0 Z",
        "5": "M 0 0 H 16 V 3 H 4 V 10.5 C 8 8 16 9 16 18 C 16 22 12 24 8 24 S 0 22 0 17 H 4 C 4 20 6 21 8 21 S 12 20 12 17 S 9 10.5 4 14 H 0 V 0 Z",
        "6": "M 8 8 C 13 8 16 11 16 16 S 13 24 8 24 S 0 21 0 16 S 2 8 10 0 H 15 L 8 8 Z M 8 11 C 5.5 11 4 13.5 4 16 S 5.5 21 8 21 S 12 18.5 12 16 S 10.5 11 8 11 Z",
        "7": "M 0 0 H 16 L 8 24 H 4 L 11 4 H 0 V 0 Z",
        "8": "M 8 0 C 13 0 16 2.5 16 7 S 11 12 12 12 C 13 12 16 14.5 16 18 S 13 24 8 24 S 0 20.5 0 17 S 5 12 4 12 C 3 12 0 9.5 0 6 S 3 0 8 0 Z M 8 3 C 6 3 4 3.5 4 6.5 S 6 10 8 10 S 12 8.5 12 6.5 S 10 3 8 3 Z M 8 14 C 6 14 4 14.5 4 17.5 S 6 21 8 21 S 12 19.5 12 17.5 S 10 14 8 14 Z",
        "9": "M 8 16 C 3 16 0 13 0 8 S 3 0 8 0 S 16 3 16 8 S 14 16 6 24 H 1 L 8 16 Z M 8 13 C 10.5 13 12 11.5 12 8 S 10.5 3 8 3 S 4 5.5 4 8 S 5.5 13 8 13 Z"
    } # glyph data for numbers, top-left is 0, 0 and size is 16 x 24

    # The Zoo of Numbers character size: 300 x 440
    d = draw.Drawing(300, 440, origin=(0, 0))

    eyeL = draw.Circle(138, 163 - (50 if LOOKS["supplements"] == "tall" else 0), 24, fill=LOOKS["bodyColor"] if SOLID else "#ffffff", stroke="#000000", stroke_width=1)
    eyeLP = draw.Circle(138, 163 - (50 if LOOKS["supplements"] == "tall" else 0), 12, fill=LOOKS["bodyColor"] if SOLID else"#000000", stroke="#000000", stroke_width=1)

    eyeR = draw.Circle(188, 163 - (50 if LOOKS["supplements"] == "tall" else 0), 24, fill=LOOKS["bodyColor"] if SOLID else"#ffffff", stroke="#000000", stroke_width=1)
    eyeRP = draw.Circle(188, 163 - (50 if LOOKS["supplements"] == "tall" else 0), 12, fill=LOOKS["bodyColor"] if SOLID else"#000000", stroke="#000000", stroke_width=1)

    if LOOKS["female"]:
        eyeLL = draw.Path(d="M 114 113 L 104 93 L 124 103 Z" if LOOKS["supplements"] == "tall" else "M 114 163 L 104 143 L 124 153 Z", fill="#000000", stroke="#000000", stroke_width=1)
        eyeRL = draw.Path(d="M 212 113 L 222 93 L 202 103 Z" if LOOKS["supplements"] == "tall" else "M 212 163 L 222 143 L 202 153 Z", fill="#000000", stroke="#000000", stroke_width=1)
    else:
        eyeLL = None
        eyeRL = None

    mouth = draw.Path(d="M 112 154 C 116 163 130 178 152 164" if LOOKS["supplements"] == "tall" else "M 112 204 C 116 213 130 228 152 214", fill="transparent", stroke="#000000", stroke_width=1)
    
    if LOOKS["mouth"] == "buck":
        mouthE = draw.Path(d="M 120 214 L 135 220 L 133 230 118 225 Z", fill=LOOKS["bodyColor"] if SOLID else"#ffffff", stroke="#000000", stroke_width=1)
    elif LOOKS["mouth"] == "saber":
        mouthE = draw.Path(d="M 120 214 L 118 230 L 127 218", fill=LOOKS["bodyColor"] if SOLID else"#ffffff", stroke="#000000", stroke_width=1)
    else:
        mouthE = None

    # Tail
    tail = draw.Group()
    if (LOOKS["tail"] == "thick" or LOOKS["tail"] == "fox" or LOOKS["tail"] == "skunk" or LOOKS["tail"] == "striped"):
        tail.append(draw.Path(d="M 120 350 Q 65 350 40 280 Q 105 275 120 330 Z", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
        if (LOOKS["tail"] == "fox"):
            tail.append(draw.Path(d="M 40 280 Q 55 278 66 281 L 50 303 Q 42 287 40 280 Z", fill=LOOKS["bodyColor"] if SOLID else LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))
        if (LOOKS["tail"] == "skunk"):
            tail.append(draw.Path(d="M 120 330 Q 105 275 40 280 L 120 340 Z", fill=LOOKS["bodyColor"] if SOLID else LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))
        if (LOOKS["tail"] == "striped"):
            tail.append(draw.Path(d="M 67 281 L 53 309 L 60 319 L 77 283 Z", fill=LOOKS["bodyColor"] if SOLID else "#00000080", stroke="#000000", stroke_width=1))
            tail.append(draw.Path(d="M 90 289 L 70 330 L 80 338 L 99 295 Z", fill=LOOKS["bodyColor"] if SOLID else "#00000080", stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "bushy"):
        tail.append(draw.Path(d="M 120 330 C 130 260 80 230 45 240 S 5 310 40 325 S 55 275 120 350", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "spiky"):
        tail.append(draw.Path(d="M 120 240 L 70 278 L 110 270 L 72 309 L 105 300 L 75 332 L 100 330 L 77 360 L 120 345", fill=LOOKS["bodyColor"] if SOLID else LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "long" or LOOKS["tail"] == "mouse"):
        tail.append(draw.Path(d="M 115 350 Q 40 320 65 255 Q 70 290 115 335", fill=(LOOKS["bodyColor"] if SOLID else ("#f8e0f8" if LOOKS["tail"] == "mouse" else LOOKS["bodyColor"])), stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "short"):
        tail.append(draw.Path(d="M 115 350 Q 80 355 70 320 Q 96 340 115 325", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "long2"):
        tail.append(draw.Path(d="M 140 350 Q 90 430 35 415 Q 65 400 115 350", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "demon"):
        tail.append(draw.Path(d="M 140 350 Q 90 380 56 372 Q 75 398 35 368 Q 75 340 56 365 Q 65 370 115 350", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "tuft" or LOOKS["tail"] == "tuft2"):
        tail.append(draw.Path(d="M 140 350 Q 90 380 35 365 Q 65 370 115 350", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
        tail.append(draw.Path(d="M 40 355 Q 30 345 35 365 Q 25 378 42 370 Q 48 380 48 367 Q 55 352 40 355 Z", fill=LOOKS["bodyColor"] if SOLID else (LOOKS["bodyColor2"] if LOOKS["tail"] == "tuft2" else "#000000"), stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "puff"):
        tail.append(draw.Circle(108, 350, 18, fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
    else:
        tail = None

    # Nose
    if (LOOKS["nose"] == "ellipse"):
        nose = draw.Ellipse(163, 195, 12, 6, fill=LOOKS["bodyColor"] if SOLID else "#000000", stroke="#000000", stroke_width=1)
    elif (LOOKS["nose"] == "circle"):
        nose = draw.Ellipse(163, 195, 12, 12, fill=LOOKS["bodyColor"] if SOLID else "#000000", stroke="#000000", stroke_width=1)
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
        nose = draw.Path(d="M 222 175 L 242 175 Q 240 190 232 200 Z", fill=LOOKS["bodyColor"] if SOLID else "#000000", stroke="#000000", stroke_width=1)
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
        horn.append(draw.Circle(160, 30, 9, fill=LOOKS["bodyColor"] if SOLID else "#000000", stroke="#000000", stroke_width=1))
        horn.append(draw.Path(d="M 135 65 L 135 30 L 145 30 L 145 65", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
        horn.append(draw.Circle(140, 30, 9, fill=LOOKS["bodyColor"] if SOLID else "#000000", stroke="#000000", stroke_width=1))
    else:
        horn = None

    # Head
    head = draw.Group()
    if (LOOKS["supplements"] == "mane" and not LOOKS["female"]):
        head.append(draw.Path(d="M 115 247 Q 150 295 185 247 Q 244 250 228 193 Q 267 148 213 125 Q 202 67 150 95 Q 98 67 87 125 Q 33 148 72 193 Q 56 250 115 247 Z", fill=LOOKS["bodyColor"] if SOLID else LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))        
    if (LOOKS["head"] == "cat" or LOOKS["head"] == "otter"):
        head.append(draw.Line(210, 190, 240, 180, stroke="#000000", stroke_width=1))        
        head.append(draw.Line(208, 200, 240, 200, stroke="#000000", stroke_width=1))        
        head.append(draw.Line(206, 210, 240, 220, stroke="#000000", stroke_width=1))        
    head.append(draw.Circle(150, 175 - (50 if LOOKS["supplements"] == "tall" else 0), 72, fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
    if (LOOKS["head"] == "dual" or LOOKS["head"] == "dual2" or LOOKS["head"] == "skunk" or LOOKS["head"] == "raccoon" or LOOKS["head"] == "tiger" or LOOKS["head"] == "cat"):
        if (LOOKS["head"] == "raccoon"):
            head.append(draw.Circle(122.5, 165, 17.5, fill=LOOKS["bodyColor"] if SOLID else "#00000080", stroke="#000000", stroke_width=1))        
            head.append(draw.Circle(202.5, 165, 17.5, fill=LOOKS["bodyColor"] if SOLID else "#00000080", stroke="#000000", stroke_width=1))

        if (LOOKS["nose"] == "point"):
            head.append(draw.Path(d="M 78 175 C 78 271 222 271 242 175 Z", fill=LOOKS["bodyColor"] if SOLID else LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))
        else:
            head.append(draw.Path(d="M 78 125 C 78 221 222 221 222 125 Z" if LOOKS["supplements"] == "tall" else "M 78 175 C 78 271 222 271 222 175 Z", fill=LOOKS["bodyColor"] if SOLID else LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))
        
        if (LOOKS["head"] == "skunk"):
            head.append(draw.Path(d="M 158 118 Q 165 130 160 142 Q 153 130 158 118 Z", fill=LOOKS["bodyColor"] if SOLID else LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))        
            head.append(draw.Path(d="M 115 112 L 185 112 C 165 100 135 100 115 112 Z", fill=LOOKS["bodyColor"] if SOLID else LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))        
        elif (LOOKS["head"] == "tiger"):
            head.append(draw.Path(d="M 141 104 L 162 140 L 164 105 Q 153 102 141 104 Z", fill=LOOKS["bodyColor"] if SOLID else "#00000080", stroke="#000000", stroke_width=1))        
            head.append(draw.Path(d="M 168 106 L 170 135 L 186 113 Q 174 107 168 106 Z", fill=LOOKS["bodyColor"] if SOLID else "#00000080", stroke="#000000", stroke_width=1))        
            head.append(draw.Path(d="M 132 106 L 150 135 L 114 113 Q 126 107 132 106 Z", fill=LOOKS["bodyColor"] if SOLID else "#00000080", stroke="#000000", stroke_width=1))        
        elif (LOOKS["head"] == "cat"):
            head.append(draw.Line(90, 190, 60, 180, stroke="#000000", stroke_width=1))        
            head.append(draw.Line(92, 200, 60, 200, stroke="#000000", stroke_width=1))        
            head.append(draw.Line(94, 210, 60, 220, stroke="#000000", stroke_width=1))        
        elif (LOOKS["head"] == "dual2"):
            head.append(draw.Path(d="M 80 185 L 65 195 L 85 205 L 75 218 L 100 224", fill=LOOKS["bodyColor"] if SOLID else LOOKS["bodyColor2"], stroke="#000000", stroke_width=1)) 
    else:
        if (LOOKS["nose"] == "point"):
            head.append(draw.Path(d="M 78 175 C 78 271 222 271 242 175 L 216 175", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
        if (LOOKS["head"] == "otter"):
            head.append(draw.Line(90, 190, 60, 180, stroke="#000000", stroke_width=1))        
            head.append(draw.Line(92, 200, 60, 200, stroke="#000000", stroke_width=1))        
            head.append(draw.Line(94, 210, 60, 220, stroke="#000000", stroke_width=1))        
    if (LOOKS["head"] == "hairy"):
        head.append(draw.Path(d="M 120 110 L 145 132 L 150 121 L 166 132 L 167 120 L 186 130 L 180 110 C 170 101.25 130 101.25 120 110 Z", fill=LOOKS["bodyColor"] if SOLID else "#00000080", stroke="#000000", stroke_width=1))        

    if (LOOKS["cap"]):
        cap = draw.Group()
        cap.append(draw.Path(d="M 105 70 H 195 C 180 30 120 30 105 70 Z" if LOOKS["supplements"] == "tall" else "M 105 120 H 195 C 180 80 120 80 105 120 Z", fill=LOOKS["clothColor"], stroke="#000000", stroke_width=1))
        cap.append(draw.Path(d="M 135 70 H 195 C 215 80 145 80 125 70 Z" if LOOKS["supplements"] == "tall" else "M 135 120 H 195 C 215 130 145 130 125 120 Z", fill=LOOKS["clothColor"], stroke="#000000", stroke_width=1))
    else:
        cap = None
        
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
    body.append(draw.Rectangle(115, 235, 70, 125, fill=LOOKS["clothColor"], stroke="#000000", stroke_width=1))
    if (LOOKS["supplements"] == "pouch" and LOOKS["female"]):
        body.append(draw.Path(d="M 125 325 C 130 360 170 360 175 325 Z", fill=LOOKS["clothColor"], stroke="#000000", stroke_width=1))        

    if (LOOKS["supplements"] == "tall"):
        neck = draw.Rectangle(132, 175, 36, 70, fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
    else:
        neck = None
        
    # Body Labels
    labelValue = str(LOOKS["label"])
    if (labelValue.isnumeric()):
        labelValueL = len(labelValue)
        
        label = draw.Group()
        for dig, val in enumerate(labelValue):
            label.append(draw.Path(pp(GLYPHS[val]).translated(complex(130 + (18 * ((dig + (0 if labelValueL < 3 else (3 - labelValueL) % 3)) % 3)) + ((3 - labelValueL) * 9 if labelValueL < 3 else 0), (320 + (15 * ((labelValueL - 1) // 3)) + (30 * ((dig - labelValueL) // 3))))).d(), fill=("#ffffff" if is_dark(LOOKS["clothColor"]) else "#000000")))
    else:
        label = None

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
    d.append(cap)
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
    file_path = Path(f'output/Zoo-701_{labelValue:>09}.svg')
    file_path.parent.mkdir(parents=True, exist_ok=True)
    
    d.save_svg(file_path)
    print(f"Character {labelValue} Made")
    
#    - primary_color: Body Primary Color in Hex
#    - secondary_color: Body Secondary Color in Hex
#    - cloth_color: Character' Clothes Color in Hex
#    - nose: Nose Type
#        - none, ellipse, circle, line, point, trunk
#    - tail: Tail Type
#        - none, thick, tuft, tuft2, fox, bushy, skunk, puff, short, long, long2, striped, mouse, spiky, demon
#    - ear: Ear Type
#        - none, triangle, triangle2, circle, tall, lens, medium, large
#    - head: Head Type/Marking
#        - none, dual, dual2, tiger, skunk, raccoon, cat, otter, hairy
#    - mouth: Mouth Supplements
#        - none, buck, saber
#    - supplements: Supplementary Elements
#        - none, pouch, antlers, tall, hump, mane, dragon
#        - Note: Tall only works properly for nose: line, ear: lens, head: dual, mouth: none
#    - label: Number to draw
#    - female: If True then the character is female
#    - cap: If True then the character has a cap (headwear)
#    - official: Whether it's an official The Zoo of Numbers character
#        - Unofficial characters should not have this turned on.
    
SPECIES_MAP = {
    0: {"name": "Bear", "nose": "ellipse", "tail": "puff", "ear": "circle", "head": "dual", "mouth": "none", "supplements": "none"},
    1: {"name": "Camel", "nose": "line", "tail": "tuft", "ear": "lens", "head": "hairy", "mouth": "none", "supplements": "hump"},
    2: {"name": "Cat", "nose": "ellipse", "tail": "long", "ear": "triangle", "head": "cat", "mouth": "none", "supplements": "none"},
    3: {"name": "Deer", "nose": "point", "tail": "short", "ear": "lens", "head": "dual", "mouth": "none", "supplements": "antlers"},
    4: {"name": "Dog", "nose": "point", "tail": "short", "ear": "triangle", "head": "dual", "mouth": "none", "supplements": "none"},
    5: {"name": "Dragon", "nose": "line", "tail": "demon", "ear": "triangle", "head": "none", "mouth": "saber", "supplements": "dragon"},
    6: {"name": "Elephant", "nose": "trunk", "tail": "tuft", "ear": "large", "head": "none", "mouth": "none", "supplements": "none"},
    7: {"name": "Fox", "nose": "point", "tail": "fox", "ear": "triangle", "head": "dual2", "mouth": "none", "supplements": "none"},
    8: {"name": "Giraffe", "nose": "line", "tail": "tuft", "ear": "lens", "head": "dual", "mouth": "none", "supplements": "tall"},
    9: {"name": "Kangaroo", "nose": "point", "tail": "long2", "ear": "triangle2", "head": "none", "mouth": "none", "supplements": "pouch"},
    10: {"name": "Lion", "nose": "ellipse", "tail": "tuft2", "ear": "circle", "head": "dual", "mouth": "none", "supplements": "mane"},
    11: {"name": "Mouse", "nose": "point", "tail": "mouse", "ear": "medium", "head": "dual2", "mouth": "none", "supplements": "none"},
    12: {"name": "Otter", "nose": "ellipse", "tail": "long2", "ear": "circle", "head": "otter", "mouth": "saber", "supplements": "none"},
    13: {"name": "Porcupine", "nose": "point", "tail": "spiky", "ear": "circle", "head": "none", "mouth": "none", "supplements": "none"},
    14: {"name": "Rabbit", "nose": "ellipse", "tail": "puff", "ear": "tall", "head": "dual", "mouth": "buck", "supplements": "none"},
    15: {"name": "Raccoon", "nose": "point", "tail": "striped", "ear": "triangle", "head": "raccoon", "mouth": "none", "supplements": "none"},
    16: {"name": "Skunk", "nose": "point", "tail": "skunk", "ear": "circle", "head": "skunk", "mouth": "none", "supplements": "none"},
    17: {"name": "Squirrel", "nose": "point", "tail": "bushy", "ear": "circle", "head": "dual", "mouth": "buck", "supplements": "none"},
    18: {"name": "Tiger", "nose": "ellipse", "tail": "long", "ear": "circle", "head": "tiger", "mouth": "none", "supplements": "none"},
    19: {"name": "Wolf", "nose": "point", "tail": "thick", "ear": "triangle", "head": "dual2", "mouth": "saber", "supplements": "none"}
}

def generate_official_gen_7_character(n):
    global SPECIES_MAP
    ATT = {
        "species": get_zoo_species(n),
        "gender": get_zoo_gender(n),
        "skin": get_skin_color(n),
        "clothes": brighten(int_to_hex(get_shirt_color(n))),
        "has_cap": has_cap(n) and n != 0
    }
    
    SKIN1 = ATT["skin"]
    SKIN1 = SKIN1[0] # color processing
    SOL = ATT["skin"][1]
    if (not SOL):
        if (ATT["species"] in [1, 12]):
            SKIN1 &= 0xffbf5f
        elif (ATT["species"] in [18]):
            SKIN1 &= 0xffff3f
    SKIN1 = int_to_hex(SKIN1)
    SKIN2 = hex_to_int(SKIN1) # more color processing
    if (ATT["species"] in [10]):
        SKIN2 = ((65536 * min(((SKIN2 & 0xff0000) >> 16) // 3 * 2, 255)) + ((256 * min(((SKIN2 & 0x00ff00) >> 8) // 3 * 2, 255)) + ((1 * min((SKIN2 & 0x0000ff) // 3 * 2, 255)))))
    else:
        SKIN2 = ((65536 * min(((SKIN2 & 0xff0000) >> 16) // 2 * 3, 255)) + ((256 * min(((SKIN2 & 0x00ff00) >> 8) // 2 * 3, 255)) + ((1 * min((SKIN2 & 0x0000ff) // 2 * 3, 255)))))

    SKIN2 = int_to_hex(SKIN2)
    
    ATTRIBUTES = SPECIES_MAP[ATT["species"]]
    generate_zoo_character(primary_color=SKIN1, secondary_color=SKIN2, cloth_color=ATT["clothes"], nose=ATTRIBUTES["nose"], tail=ATTRIBUTES["tail"], ear=ATTRIBUTES["ear"], head=ATTRIBUTES["head"], mouth=ATTRIBUTES["mouth"], supplements=ATTRIBUTES["supplements"], label=n, female=ATT["gender"] == 1, cap=ATT["has_cap"], solid=SOL, official=True)
    
if __name__ == "__main__": # Ensuring imports won't trigger it.
    print("Enter number or range (e.g. 42 or 4-8):")
    inp = input("> ")
    
    inp = inp.replace(" -", "-")
    inp = inp.replace("- ", "-")
    
    try:
        if not "-" in inp:
            if (int(inp) > 10**12):
                print("Value too big.")
            else:
                generate_official_gen_7_character(int(inp))

                print("Characters generated in 'output' folder.")
        else:
            inp = inp.split("-")
            if (len(inp) > 2 or not inp[0].isdigit() or not inp[1].isdigit()):
                print("Invalid range.")
            elif (int(inp[1]) < int(inp[0])):
                print("No characters were generated.")
            elif (int(inp[1]) > 10**12):
                print("Value too big.")
            else:
                count = int(inp[1]) - int(inp[0]) + 1
                if (count > 500): # safety check so that users don't accidentally make too many files at once
                    if (count <= 10000):
                        if (input(f"This will generate {count} files. Are you really sure? (y/n): ").lower() != "y"):
                            sys.exit()
                    else:
                        print("You can only generate up to 10,000 files at once.")
                        sys.exit()
                for i in range(int(inp[0]), int(inp[1]) + 1):
                    generate_official_gen_7_character(i)
                    if (i % 100 == 0): # Rate-limiting to slow down generation; improving performance for the system
                        time.sleep(0.5)
                
                print("Characters generated in 'output' folder.")
    except:
        print("Invalid value.")