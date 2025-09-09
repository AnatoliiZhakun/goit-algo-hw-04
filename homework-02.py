import math
import matplotlib.pyplot as plt


def koch(ax, x1, y1, x2, y2, n):
    """Рекурсивно малює криву Коха між двома точками."""
    if n == 0:
        ax.plot([x1, x2], [y1, y2], color="blue", linewidth=1)
        return

    dx, dy = x2 - x1, y2 - y1

    # точки, що ділять відрізок на 3 частини
    xA, yA = x1 + dx / 3.0, y1 + dy / 3.0
    xB, yB = x1 + 2 * dx / 3.0, y1 + 2 * dy / 3.0

    # вершина "зубця" 
    cos60 = 0.5
    sin60 = math.sqrt(3) / 2.0
    ux, uy = xB - xA, yB - yA
    xC = xA + ux * cos60 + uy * sin60  
    yC = yA - ux * sin60 + uy * cos60  

    # рекурсія для 4 сегментів
    koch(ax, x1, y1, xA, yA, n - 1)
    koch(ax, xA, yA, xC, yC, n - 1)
    koch(ax, xC, yC, xB, yB, n - 1)
    koch(ax, xB, yB, x2, y2, n - 1)


def draw_snowflake(level: int, size: float = 1.0):
    """Малює повну сніжинку Коха (3 сторони трикутника)."""
    fig, ax = plt.subplots()

    # координати вершин рівностороннього трикутника
    h = math.sqrt(3) / 2 * size
    p1 = (-size / 2, -h / 3)
    p2 = (size / 2, -h / 3)
    p3 = (0, 2 * h / 3)

    # малюємо три сторони
    koch(ax, *p1, *p2, level)
    koch(ax, *p2, *p3, level)
    koch(ax, *p3, *p1, level)

    ax.set_aspect("equal")
    ax.axis("off")
    plt.show()


def main():
    try:
        level = int(input("Введіть рівень рекурсії (0–7 рекомендовано): "))
        if level < 0:
            print("Рівень рекурсії не може бути від’ємним")
            return
        if level > 7:
            print("Увага: рівень занадто високий, малювання може бути повільним.")
        draw_snowflake(level)
    except ValueError:
        print("Будь ласка, введіть ціле число")


if __name__ == "__main__":
    main()
