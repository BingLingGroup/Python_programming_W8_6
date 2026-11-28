import os

import svgwrite

import inputChoice
from drawLib import drawSquare, drawCircle, saveSvg, squareInfo, circleInfo

HERE = os.path.abspath(os.path.dirname(__file__))


def showOptions() -> None:
    print("""Options:
1 - Draw square
2 - Draw circle
3 - Save svg
0 - Exit""")
    return None


def main() -> None:
    print("Program starting.")
    dwg = svgwrite.Drawing()
    while True:
        choice = inputChoice.process_input(min=0, max=3)
        if choice == 1:
            newSquare = squareInfo.getFromInput()
            drawSquare(
                PDwg=dwg,
                left=newSquare.left,
                top=newSquare.top,
                sideLength=newSquare.side,
                color=newSquare.fill,
                strokeColor=newSquare.stroke)
        elif choice == 2:
            newCircle = circleInfo.getFromInput()
            drawCircle(
                PDwg=dwg,
                centerX=newCircle.x,
                centerY=newCircle.y,
                radius=newCircle.radius,
                color=newCircle.fill,
                stroke=newCircle.stroke)
        elif choice == 3:
            filename = input("Insert filename: ")
            print("Saving file to \"{filename}\"".format(filename=filename))
            answer = input("Proceed (y/n)?: ")
            if answer == "y":
                filename = os.path.join(HERE, filename)
                saveSvg(PDwg=dwg, 
                        filename=filename)
                print("Vector saved successfully!")
            else:
                print("Saving cancelled.")
        else:
            print("Exiting program.")
            break
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
