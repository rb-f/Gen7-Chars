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

# SPECIES CHECKLIST (12 / 20)
#
# [X] bear      [ ] dragon    [ ] lion      [X] raccoon  
# [ ] camel     [ ] elephant  [X] mouse     [X] skunk    
# [X] cat       [X] fox       [ ] otter     [X] squirrel 
# [ ] deer      [ ] giraffe   [X] porcupine [X] tiger    
# [X] dog       [ ] kangaroo  [X] rabbit    [X] wolf     

def generate_zoo_character(opts):
    LOOKS = {
        "bodyColor": "#e09020",
          # The primary color of the body.
        
        "bodyColor2": "#f0d070",
          # The secondary color of the body.
        
        "clothColor": "#00af60",
          # The color of the character's clothes.
        
        "nose": "point",
          # Nose shape (can be none, ellipse, circle, line, point)
        
        "tail": "spiky",
          # Tail shape (can be none, thick, fox, bushy, skunk, puff, short, long, striped, mouse, spiky)
        
        "ear": "circle",
          # Ear shape (can be none, triangle, circle, tall, lens, medium, large)

        "head": "none",
          # Head/face shape and marking (can be none, dual, dual2, tiger, skunk, raccoon, cat)

        "mouth": "none",
          # Mouth type (can be none, buck, saber)

        "female": False,
          # Makes it female, does some changes like eyelashes, kangaroos' pouches, etc.    
        
        "official": True
          # Whether it's an official The Zoo of Numbers character. Do not set it to True unless accepted by the owner.
    }

    # The Zoo of Numbers character size: 300 x 440
    d = draw.Drawing(300, 440, origin=(0, 0))

    eyeL = draw.Circle(138, 163, 24, fill="#ffffff", stroke="#000000", stroke_width=1)
    eyeLP = draw.Circle(138, 163, 12, fill="#000000", stroke="#000000", stroke_width=1)

    eyeR = draw.Circle(188, 163, 24, fill="#ffffff", stroke="#000000", stroke_width=1)
    eyeRP = draw.Circle(188, 163, 12, fill="#000000", stroke="#000000", stroke_width=1)

    if LOOKS["female"]:
        eyeLL = draw.Path(d="M 114 163 L 104 143 L 124 153 Z", fill="#000000", stroke="#000000", stroke_width=1)
        eyeRL = draw.Path(d="M 212 163 L 222 143 L 202 153 Z", fill="#000000", stroke="#000000", stroke_width=1)
    else:
        eyeLL = None
        eyeRL = None

    mouth = draw.Path(d="M 112 204 C 116 213 130 228 152 214", fill="transparent", stroke="#000000", stroke_width=1)
    
    if LOOKS["mouth"] == "buck":
        mouthE = draw.Path(d="M 120 214 Q 130 221 135 220 L 133 230 118 225 Z", fill="#ffffff", stroke="#000000", stroke_width=1)
    elif LOOKS["mouth"] == "saber":
        mouthE = draw.Path(d="M 120 214 L 120 225 L 127 218", fill="#ffffff", stroke="#000000", stroke_width=1)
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
        tail.append(draw.Path(d="M 120 240 L 75 278 L 105 270 L 71 309 L 105 300 L 70 332 L 100 330 L 70 365 L 120 355", fill=LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))
    elif (LOOKS["tail"] == "long" or LOOKS["tail"] == "mouse"):
        tail.append(draw.Path(d="M 115 350 Q 40 320 65 255 Q 70 290 115 335", fill=("#f8e0f8" if LOOKS["tail"] == "mouse" else LOOKS["bodyColor"]), stroke="#000000", stroke_width=1))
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
        nose = draw.Line(156, 190, 170, 190, stroke="#000000", stroke_width=1)
    elif (LOOKS["nose"] == "point"):
        nose = draw.Path(d="M 222 175 L 242 175 Q 240 190 232 200 Z", fill="#000000", stroke="#000000", stroke_width=1)
    else:
        nose = None

    # Ear
    if (LOOKS["ear"] == "triangle"):
        earL = draw.Path(d="M 90 145 L 90 75 L 160 145", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
        earR = draw.Path(d="M 210 145 L 210 75 L 140 145", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
    elif (LOOKS["ear"] == "lens"):
        earL = draw.Path(d="M 95 130 Q 80 125 70 95 Q 140 95 105 135", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
        earR = draw.Path(d="M 205 130 Q 220 125 230 95 Q 160 95 195 135", fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1)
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

    # Head
    head = draw.Group()
    head.append(draw.Circle(150, 175, 72, fill=LOOKS["bodyColor"], stroke="#000000", stroke_width=1))
    if (LOOKS["head"] == "dual" or LOOKS["head"] == "dual2" or LOOKS["head"] == "skunk" or LOOKS["head"] == "raccoon" or LOOKS["head"] == "tiger" or LOOKS["head"] == "cat"):
        if (LOOKS["head"] == "raccoon"):
            head.append(draw.Circle(122.5, 165, 17.5, fill="#00000080", stroke="#000000", stroke_width=1))        
            head.append(draw.Circle(202.5, 165, 17.5, fill="#00000080", stroke="#000000", stroke_width=1))
        elif (LOOKS["head"] == "cat"):
            head.append(draw.Line(210, 190, 240, 180, stroke="#000000", stroke_width=1))        
            head.append(draw.Line(208, 200, 240, 200, stroke="#000000", stroke_width=1))        
            head.append(draw.Line(206, 210, 240, 220, stroke="#000000", stroke_width=1))        

        if (LOOKS["nose"] == "point"):
            head.append(draw.Path(d="M 78 175 C 78 271 222 271 242 175 Z", fill=LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))
        else:
            head.append(draw.Path(d="M 78 175 C 78 271 222 271 222 175 Z", fill=LOOKS["bodyColor2"], stroke="#000000", stroke_width=1))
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
            
    body = draw.Rectangle(115, 200, 70, 160, fill=LOOKS["clothColor"], stroke="#000000", stroke_width=1)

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
    d.append(armR)
    if LOOKS["ear"] != "none":
        d.append(earL)    
        d.append(earR)    
    d.append(body)
    d.append(head)
    d.append(mouth)
    d.append(mouthE)
    if LOOKS["nose"] != "none":
        d.append(nose)    
    d.append(eyeRL)
    d.append(eyeR)
    d.append(eyeRP)
    d.append(eyeLL)
    d.append(eyeL)
    d.append(eyeLP)
    d.append(armL)

    # Save final character
    d.save_svg('character_1.svg')
    print("Done")

if __name__ == "__main__": # Ensuring imports won't trigger it.
    generate_zoo_character(None) # under development: None