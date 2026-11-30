"""
File: my_drawing.py
Name: Emma L
----------------------
This file uses the campy module to
draw on a GWindow object.
"""

from campy.graphics.gobjects import GOval, GRect, GLine, GPolygon
from campy.graphics.gwindow import GWindow


def main():
    window = GWindow(width=800, height=500, title='chicken')
    wing = GOval(70, 50, x=435, y=270)
    wing.filled = True
    wing.fill_color = 'gold'
    body = GRect(140, 100, x=400, y=250)
    body.filled = True
    body.fill_color = 'khaki'
    butt = GRect(20, 50, x=540, y=250)
    butt.filled = True
    butt.fill_color = 'khaki'
    leg = GLine(470, 350, 470, 400)
    feet = GRect(30,10, x=440, y=390 )
    leg1 = GLine(490, 350, 490, 400)
    feet1 = GRect(30, 10, x=460, y=390)
    feet1.filled = True
    feet.filled = True
    feet1.fill_color  = 'orange'
    feet.fill_color = 'orange'
    head = GRect(60, 80, x=380, y=195)
    head.filled = True
    head.fill_color = 'khaki'
    beak = GRect(50, 10, x=360, y=230)
    beak.filled = True
    beak.fill_color = 'orange'
    eye = GOval(3,3, x=425, y= 230)
    eye.filled = True
    eye.fill_color = 'black'
    hair = GLine(410, 195, 410, 180)
    two = GLine(415, 195, 415, 175)
    sun = GOval(90,90, x=50, y=50)
    sun.filled = True
    sun.fill_color = 'yellow'
    floor = GRect(1000,600, x=0, y=300)
    floor.filled = True
    floor.fill_color = 'light green'
    grass = GPolygon()
    grass.filled = True
    grass.fill_color = 'grey'
    grass.add_vertex((30, 330))
    grass.add_vertex((50, 400))
    grass.add_vertex((10, 400))
    rass = GPolygon()
    rass.filled = True
    rass.fill_color = 'grey'
    rass.add_vertex((330, 320))
    rass.add_vertex((350, 370))
    rass.add_vertex((310,370))

    window.add(floor)
    window.add(sun)
    window.add(grass)
    window.add(two)
    window.add(hair)
    window.add(rass)
    window.add(leg1)
    window.add(feet1)
    window.add(leg)
    window.add(feet)
    window.add(butt)
    window.add(body)
    window.add(wing)
    window.add(head)
    window.add(beak)
    window.add(eye)
if __name__ == '__main__':
    main()
