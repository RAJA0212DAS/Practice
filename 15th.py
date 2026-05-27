def heartB(k: float) -> float:
    return 15 * math.sin(k) ** 3

def heartA(k: float) -> float:
    return 12 * math.cos(k) - 5 * \
           math.cos(2 * k) - 2 * \
           math.cos(3 * k) - \
           math.cos(4 * k)

speed(0)
bgcolor("black")
for i in range(6000):
    goto(heartA(i) * 20, heartB(i) * 20)
    # goto(x, y): move turtle to coordinates
    # without drawing a line
    clr = random.randint(0, 255)
    pencolor(clr, 0, 0)
    goto(0, 0)  # Home
done()
