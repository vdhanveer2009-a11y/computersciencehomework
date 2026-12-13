from shapes import *

pen = turtle.Turtle()
pen.speed(0)

drawSnowball(pen, 0, -100, 80)
drawSnowball(pen, 0, 40, 50)

drawEye(pen, -20, 55)
drawEye(pen, 20, 55)

drawNose(pen, 0, 35)
drawMouth(pen, 0, 15)

drawButton(pen, 0, -40)
drawButton(pen, 0, -70)
drawButton(pen, 0, -100)

drawArm(pen, -70, -30, -130, 20)
drawArm(pen, 70, -30, 130, 20)

drawHat(pen, 0, 90)
drawScarf(pen, 0, -10)

turtle.done()
