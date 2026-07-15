import tkinter as tk
import math


def rungame():
    WIDTH = 900
    HEIGHT = 500

    root = tk.Tk()
    root.title("Football Game")

    canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="green")
    canvas.pack()

    # สนาม
    canvas.create_line(WIDTH // 2, 0, WIDTH // 2, HEIGHT, fill="white", width=3)
    canvas.create_oval(
        WIDTH // 2 - 60,
        HEIGHT // 2 - 60,
        WIDTH // 2 + 60,
        HEIGHT // 2 + 60,
        outline="white",
        width=3,
    )

    canvas.create_rectangle(0, 180, 20, 320, fill="white")
    canvas.create_rectangle(WIDTH - 20, 180, WIDTH, 320, fill="white")

    score1 = 0
    score2 = 0

    score_text = canvas.create_text(
        WIDTH // 2,
        30,
        text="0 : 0",
        fill="white",
        font=("Arial", 24, "bold"),
    )

    # ผู้เล่น
    player1 = canvas.create_oval(100, 220, 140, 260, fill="blue")
    player2 = canvas.create_oval(760, 220, 800, 260, fill="red")

    # ลูกบอล
    ball = canvas.create_oval(435, 235, 465, 265, fill="white")

    ball_dx = 0
    ball_dy = 0

    keys = {}

    def key_press(event):
        keys[event.keysym] = True

    def key_release(event):
        keys[event.keysym] = False

    root.bind("<KeyPress>", key_press)
    root.bind("<KeyRelease>", key_release)

    PLAYER_SPEED = 6
    BALL_FRICTION = 0.99

    def move_player(player, dx, dy):
        x1, y1, x2, y2 = canvas.coords(player)

        if x1 + dx < 0:
            dx = -x1
        if x2 + dx > WIDTH:
            dx = WIDTH - x2
        if y1 + dy < 0:
            dy = -y1
        if y2 + dy > HEIGHT:
            dy = HEIGHT - y2

        canvas.move(player, dx, dy)

    def collide(player):
        nonlocal ball_dx, ball_dy

        px1, py1, px2, py2 = canvas.coords(player)
        bx1, by1, bx2, by2 = canvas.coords(ball)

        pcx = (px1 + px2) / 2
        pcy = (py1 + py2) / 2

        bcx = (bx1 + bx2) / 2
        bcy = (by1 + by2) / 2

        dist = math.hypot(bcx - pcx, bcy - pcy)

        if dist < 35:
            angle = math.atan2(bcy - pcy, bcx - pcx)
            ball_dx = math.cos(angle) * 8
            ball_dy = math.sin(angle) * 8

    def reset_ball():
        nonlocal ball_dx, ball_dy

        x1, y1, x2, y2 = canvas.coords(ball)
        cx = (x1 + x2) / 2
        cy = (y1 + y2) / 2

        canvas.move(ball, WIDTH / 2 - cx, HEIGHT / 2 - cy)

        ball_dx = 0
        ball_dy = 0

    def update():
        nonlocal ball_dx, ball_dy, score1, score2

        # Player1 (WASD)
        if keys.get("w"):
            move_player(player1, 0, -PLAYER_SPEED)
        if keys.get("s"):
            move_player(player1, 0, PLAYER_SPEED)
        if keys.get("a"):
            move_player(player1, -PLAYER_SPEED, 0)
        if keys.get("d"):
            move_player(player1, PLAYER_SPEED, 0)

        # Player2 (Arrow Keys)
        if keys.get("Up"):
            move_player(player2, 0, -PLAYER_SPEED)
        if keys.get("Down"):
            move_player(player2, 0, PLAYER_SPEED)
        if keys.get("Left"):
            move_player(player2, -PLAYER_SPEED, 0)
        if keys.get("Right"):
            move_player(player2, PLAYER_SPEED, 0)

        collide(player1)
        collide(player2)

        canvas.move(ball, ball_dx, ball_dy)

        ball_dx *= BALL_FRICTION
        ball_dy *= BALL_FRICTION

        x1, y1, x2, y2 = canvas.coords(ball)

        # ชนกำแพงบน-ล่าง
        if y1 <= 0 or y2 >= HEIGHT:
            ball_dy *= -1

        # ยิงประตูซ้าย
        if x1 <= 0 and 180 < (y1 + y2) / 2 < 320:
            score2 += 1
            canvas.itemconfig(score_text, text=f"{score1} : {score2}")
            reset_ball()

        # ยิงประตูขวา
        elif x2 >= WIDTH and 180 < (y1 + y2) / 2 < 320:
            score1 += 1
            canvas.itemconfig(score_text, text=f"{score1} : {score2}")
            reset_ball()

        # ชนกำแพงซ้าย-ขวา
        elif x1 <= 0 or x2 >= WIDTH:
            ball_dx *= -1

        root.after(16, update)

    update()
    root.mainloop()


if __name__ == "__main__":
    rungame()