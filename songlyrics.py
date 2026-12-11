import tkinter as tk
import colorsys

# ---------- Settings ----------
FONT_NAME = "Arial"
FONT_SIZE = 50          # increase for bigger text
BG_COLOR = "#0d0d1a"
TYPE_SPEED_MS = 30      # smaller = faster typing

# (start_time_in_seconds, line)
lyrics = [
    (0.0,  "Aazma raha mujhe kyon,"),
    (4.0,  "Aa bhi jaa kahin se ab tu.."),
    (8.0,  "Kaise main jiyunga tere bina...."),
    (14.0, "Seene mein jo dhadkanein hain,Tere naam pe chale hain."),
    (18.0, "Kaise main jiyunga tere bina...."),
]


def hue_to_hex(h):
    # same values as the terminal version: saturation 0.75, value 1.0
    r, g, b = colorsys.hsv_to_rgb(h % 1.0, 0.75, 1.0)
    return "#{:02x}{:02x}{:02x}".format(int(r * 255), int(g * 255), int(b * 255))


class LyricPlayer:
    def __init__(self, root):
        self.root = root
        root.title("Lyrics")
        root.configure(bg=BG_COLOR)
        root.attributes("-fullscreen", True)
        root.bind("<Escape>", lambda e: root.destroy())

        self.text = tk.Text(
            root,
            font=(FONT_NAME, FONT_SIZE, "bold"),
            bg=BG_COLOR,
            fg="white",
            bd=0,
            highlightthickness=0,
            wrap="word",
            height=3,
            cursor="none",
            state="disabled",
        )
        self.text.tag_configure("center", justify="center")
        self.text.place(relx=0.5, rely=0.5, relwidth=0.9, anchor="center")

        for index, (t, line) in enumerate(lyrics):
            root.after(int(t * 1000), self.start_line, index, line)

        end_ms = int((lyrics[-1][0] + 6) * 1000)
        root.after(end_ms, root.destroy)

    def start_line(self, index, line):
        self.text.config(state="normal")
        self.text.delete("1.0", "end")
        self.text.config(state="disabled")
        self.type_char(index, line, 0)

    def type_char(self, index, line, pos):
        if pos >= len(line):
            return
        base_hue = (index * 0.17) % 1.0
        hue = base_hue + pos / max(len(line), 1) * 0.25   # same gradient as terminal
        tag = f"c{index}_{pos}"
        self.text.tag_configure(tag, foreground=hue_to_hex(hue))

        self.text.config(state="normal")
        self.text.insert("end", line[pos], (tag, "center"))
        self.text.config(state="disabled")

        self.root.after(TYPE_SPEED_MS, self.type_char, index, line, pos + 1)


if __name__ == "__main__":
    root = tk.Tk()
    LyricPlayer(root)
    root.mainloop()