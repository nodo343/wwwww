import math
import random
import tkinter as tk
from tkinter import font


WIDTH = 900
HEIGHT = 620
MARI_MESSAGES = [
    "მარი, შენ ხარ ჩემი ყველაზე თბილი ფიქრი.",
    "შენი ღიმილი მთელ დღეს მილამაზებს.",
    "ყველა პატარა მომენტიც განსაკუთრებულია, როცა შენზე ვფიქრობ.",
    "მარი, შენთან ერთად ყველაფერი უფრო ლამაზია.",
    "ეს პატარა სამყარო მხოლოდ შენთვისაა. <3",
]


class HeartGift:
    def __init__(self, root):
        self.root = root
        self.root.title("მარი <3")
        self.root.geometry(f"{WIDTH}x{HEIGHT}")
        self.root.minsize(720, 520)
        self.root.configure(bg="#200816")

        self.canvas = tk.Canvas(root, highlightthickness=0, bg="#200816")
        self.canvas.pack(fill="both", expand=True)

        self.title_font = font.Font(family="Segoe UI", size=48, weight="bold")
        self.text_font = font.Font(family="Segoe UI", size=18)
        self.button_font = font.Font(family="Segoe UI", size=14, weight="bold")

        self.hearts = []
        self.sparkles = []
        self.time = 0
        self.message_index = 0

        self._build_scene()
        self._bind_events()
        self._animate()

    def _build_scene(self):
        self.canvas.delete("all")
        self._draw_background()

        self.title_id = self.canvas.create_text(
            WIDTH // 2,
            150,
            text="მარი",
            fill="#fff5fa",
            font=self.title_font,
            anchor="center",
        )
        self.subtitle_id = self.canvas.create_text(
            WIDTH // 2,
            215,
            text="ეს პატარა საჩუქარი შენთვისაა",
            fill="#ffd4e6",
            font=self.text_font,
            anchor="center",
        )
        self.message_id = self.canvas.create_text(
            WIDTH // 2,
            300,
            text=MARI_MESSAGES[0],
            fill="#ffffff",
            font=self.text_font,
            width=620,
            justify="center",
            anchor="center",
        )

        self.big_heart_id = self._create_heart(WIDTH // 2, 405, 4.2, "#ff4f8b", "#ffd1df")
        self.button_bg = self.canvas.create_rectangle(
            WIDTH // 2 - 150,
            520,
            WIDTH // 2 + 150,
            572,
            fill="#ffffff",
            outline="#ff8ab3",
            width=2,
        )
        self.button_text = self.canvas.create_text(
            WIDTH // 2,
            546,
            text="დააჭირე გულს",
            fill="#8d1749",
            font=self.button_font,
            anchor="center",
        )

        for _ in range(42):
            self._add_floating_heart(initial=True)
        for _ in range(35):
            self._add_sparkle()

    def _draw_background(self):
        bands = [
            ("#200816", 0),
            ("#351028", 90),
            ("#55143a", 210),
            ("#81204f", 360),
            ("#b12c62", 520),
        ]
        for color, y in bands:
            self.canvas.create_rectangle(0, y, WIDTH, y + 160, fill=color, outline=color)
        self.canvas.create_oval(-140, 380, 310, 760, fill="#f8b6cf", outline="", stipple="gray25")
        self.canvas.create_oval(625, -120, 1040, 260, fill="#ff8ab3", outline="", stipple="gray25")

    def _bind_events(self):
        self.canvas.tag_bind(self.button_bg, "<Button-1>", self._next_message)
        self.canvas.tag_bind(self.button_text, "<Button-1>", self._next_message)
        self.canvas.tag_bind(self.big_heart_id, "<Button-1>", self._next_message)
        self.root.bind("<space>", self._next_message)

    def _create_heart(self, x, y, scale, fill, outline=""):
        points = []
        for step in range(0, 360, 8):
            t = math.radians(step)
            px = 16 * math.sin(t) ** 3
            py = (
                13 * math.cos(t)
                - 5 * math.cos(2 * t)
                - 2 * math.cos(3 * t)
                - math.cos(4 * t)
            )
            points.extend((x + px * scale, y - py * scale))
        return self.canvas.create_polygon(points, fill=fill, outline=outline, smooth=True, width=2)

    def _add_floating_heart(self, initial=False):
        size = random.uniform(0.7, 1.8)
        x = random.randint(25, WIDTH - 25)
        y = random.randint(40, HEIGHT - 30) if initial else HEIGHT + 35
        colors = ["#ff5c9a", "#ff7dad", "#ffd1df", "#ffffff", "#ff3f75"]
        item_id = self._create_heart(x, y, size, random.choice(colors))
        self.hearts.append(
            {
                "id": item_id,
                "x": x,
                "y": y,
                "speed": random.uniform(0.45, 1.35),
                "drift": random.uniform(0.8, 2.2),
                "phase": random.uniform(0, math.tau),
                "scale": size,
            }
        )

    def _add_sparkle(self):
        x = random.randint(20, WIDTH - 20)
        y = random.randint(20, HEIGHT - 20)
        size = random.randint(2, 4)
        item_id = self.canvas.create_oval(
            x - size,
            y - size,
            x + size,
            y + size,
            fill="#fff8cf",
            outline="",
        )
        self.sparkles.append({"id": item_id, "phase": random.uniform(0, math.tau)})

    def _next_message(self, event=None):
        self.message_index = (self.message_index + 1) % len(MARI_MESSAGES)
        self.canvas.itemconfigure(self.message_id, text=MARI_MESSAGES[self.message_index])

        for _ in range(10):
            self._add_floating_heart()

        self.canvas.itemconfigure(self.button_bg, fill="#ffe7f0")
        self.root.after(120, lambda: self.canvas.itemconfigure(self.button_bg, fill="#ffffff"))

    def _animate(self):
        self.time += 0.04

        pulse = 1 + math.sin(self.time * 3) * 0.035
        self.canvas.scale(self.big_heart_id, WIDTH // 2, 405, pulse, pulse)

        title_float = math.sin(self.time * 1.6) * 5
        self.canvas.coords(self.title_id, WIDTH // 2, 150 + title_float)
        self.canvas.coords(self.subtitle_id, WIDTH // 2, 215 + title_float * 0.4)

        for heart in list(self.hearts):
            old_x = heart["x"]
            old_y = heart["y"]
            heart["y"] -= heart["speed"]
            heart["x"] += math.sin(self.time + heart["phase"]) * heart["drift"] * 0.08
            self.canvas.move(heart["id"], heart["x"] - old_x, heart["y"] - old_y)
            if heart["y"] < -45:
                self.canvas.delete(heart["id"])
                self.hearts.remove(heart)
                self._add_floating_heart()

        for sparkle in self.sparkles:
            glow = int(190 + math.sin(self.time * 2 + sparkle["phase"]) * 45)
            color = f"#{glow:02x}{glow:02x}ff"
            self.canvas.itemconfigure(sparkle["id"], fill=color)

        self.root.after(30, self._animate)


def main():
    root = tk.Tk()
    HeartGift(root)
    root.mainloop()


if __name__ == "__main__":
    main()
