import math
from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle, Polygon


def drawSquare(PDwg: Drawing, left=None, top=None, sideLength=None, color=None, strokeColor=None) -> None:
    if left is None:
        print("Insert square")
        left = int(input("- Left edge position: "))
        top = int(input("- Top edge position: "))
        sideLength = int(input("- Side length: "))
        color = input("- Fill color: ")
        strokeColor = input("- Stroke color: ")
    PDwg.add(Rect(insert=(left, top), size=(sideLength, sideLength), fill=color, stroke=strokeColor))
    return None


def drawCircle(PDwg: Drawing, centerX=None, centerY=None, radius=None, color=None, stroke=None) -> None:
    if centerX is None:
        print("Insert circle")
        centerX = int(input("- Center X coord: "))
        centerY = int(input("- Center Y coord: "))
        radius = int(input("- Radius: "))
        color = input("- Fill color: ")
        stroke = input("- Stroke color: ")
    PDwg.add(Circle(center=(centerX, centerY), r=radius, fill=color, stroke=stroke))
    return None


def saveSvg(PDwg: Drawing, filename=None) -> None:
    if filename is None:
        filename = input("Insert filename: ")
        print('Saving file to "{}"'.format(filename))
        proceed = input("Proceed (y/n)?: ").lower()
        if proceed == "n":
            print("Vector saving cancelled!")
            return None
        if proceed != "y":
            print("Unknown choice!")
            return None
    PDwg.filename = filename
    PDwg.save(pretty=True, indent=2)
    print("Vector saved successfully!")
    return None


def drawHexagon(PDwg, centerX = None, centerY = None, apothem = None, color = None, stroke = None) -> None:
    if centerX is None:
        print("Insert hexagon")
        centerX = int(input("- Center X coord: "))
        centerY = int(input("- Center Y coord: "))
        apothem = int(input("- Apothem length: "))
        color = input("- Fill color: ")
        stroke = input("- Stroke color: ")
    circumradius = apothem / math.cos(math.radians(30))

    points = []
    for angle in (-60, 0, 60, 120, 180, 240):
        x = centerX + circumradius * math.cos(math.radians(angle))
        y = centerY + circumradius * math.sin(math.radians(angle))
        points.append((round(x), round(y)))
    PDwg.add(Polygon(points=points, fill=color, stroke=stroke))
    return None