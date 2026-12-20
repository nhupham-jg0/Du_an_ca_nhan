import colorsys
import random
import tkinter as tk

SIZE, MAX_FLIPS, PX = 6, 150, 66
ICONS = ["🍎", "🍌", "🍇", "🍉", "🍒", "🍍", "🥝", "🍑", "🥥",
         "🍋", "🍓", "🫐", "⭐", "♥", "◆", "●", "▲", "■"]
# (màu nền, màu viền, màu chữ) của thẻ úp và thẻ đang lật
STYLE = {"hidden": ("#3b82f6", "#2563eb", "white"),
         "open": ("#f8fafc", "#3b82f6", "")}


def pair_color(i):
    """Màu riêng cho biểu tượng thứ i: (màu nhạt làm nền, màu đậm làm viền và chữ)."""
    hue = i / len(ICONS)  # chia đều 18 màu trên vòng màu
    to_hex = lambda rgb: "#%02x%02x%02x" % tuple(int(v * 255) for v in rgb)
    return (to_hex(colorsys.hsv_to_rgb(hue, 0.18, 1)),
            to_hex(colorsys.hsv_to_rgb(hue, 0.85, 0.75)))


class MemoryGame:
    def __init__(self, root):
        self.root = root
        root.title("Lật thẻ 6x6")
        root.resizable(False, False)
        root.configure(bg="white")

        self.info = tk.Label(root, font=("Arial", 12, "bold"), bg="white", pady=8)
        self.info.pack()
        grid = tk.Frame(root, bg="white", padx=14)
        grid.pack()
        tk.Button(root, text="Chơi lại", font=("Arial", 11, "bold"), bg="#e11d48", fg="white",
                  relief="flat", padx=28, pady=7, command=self.new_game).pack(pady=12)

        # Tạo 36 thẻ một lần; mỗi thẻ là 1 Canvas gồm hình bo góc + chữ
        self.cards = {}
        for r in range(SIZE):
            for c in range(SIZE):
                cv = tk.Canvas(grid, width=PX, height=PX, bg="white", highlightthickness=0)
                cv.grid(row=r, column=c, padx=4, pady=4)
                shape = self.round_rect(cv, 2, 2, PX - 2, PX - 2)
                label = cv.create_text(PX // 2, PX // 2, font=("Segoe UI Emoji", 19, "bold"))
                cv.bind("<Button-1>", lambda e, p=(r, c): self.click(p))
                self.cards[(r, c)] = (cv, shape, label)

        self.hide_id = None
        self.new_game()

    @staticmethod
    def round_rect(cv, x1, y1, x2, y2, r=15):
        pts = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2,
               x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
        return cv.create_polygon(pts, smooth=True, width=2)

    def new_game(self):
        if self.hide_id:  # hủy lệnh úp thẻ còn chờ của ván cũ
            self.root.after_cancel(self.hide_id)
            self.hide_id = None
        icons = ICONS * 2
        random.shuffle(icons)
        self.board = dict(zip(self.cards, icons))  # ô -> biểu tượng
        order = random.sample(range(len(ICONS)), len(ICONS))  # mỗi ván màu mỗi hình một khác
        self.colors = {icon: pair_color(i) for icon, i in zip(ICONS, order)}
        self.flips, self.first, self.locked, self.done = MAX_FLIPS, None, False, set()
        for pos in self.cards:
            self.show(pos, "hidden")
        self.update_info()

    def show(self, pos, state):
        cv, shape, label = self.cards[pos]
        fill, outline, fg = STYLE["hidden" if state == "hidden" else "open"]
        if state != "hidden":  # thẻ lật: chữ lấy màu đậm riêng của biểu tượng
            pastel, strong = self.colors[self.board[pos]]
            fg = strong
            if state == "done":  # ghép đúng: nền màu nhạt, viền màu đậm
                fill, outline = pastel, strong
        cv.itemconfig(shape, fill=fill, outline=outline)
        cv.itemconfig(label, text="?" if state == "hidden" else self.board[pos], fill=fg)

    def click(self, pos):
        if self.locked or pos == self.first or pos in self.done:
            return
        self.flips -= 1
        self.show(pos, "open")

        if self.first is None:  # lật thẻ thứ nhất
            self.first = pos
        elif self.board[self.first] == self.board[pos]:  # thẻ thứ hai: đúng cặp
            for p in (self.first, pos):
                self.done.add(p)
                self.show(p, "done")
            self.first = None
        else:  # thẻ thứ hai: sai cặp, chờ 0.6s rồi úp lại
            self.locked = True
            self.hide_id = self.root.after(600, self.hide, self.first, pos)
            self.first = None

        self.update_info()
        if len(self.done) == len(self.cards):
            self.end(True)
        elif self.flips == 0 and not self.hide_id:
            self.end(False)

    def hide(self, p1, p2):
        self.hide_id = None
        self.locked = False
        for p in (p1, p2):
            self.show(p, "hidden")
        if self.flips == 0:
            self.end(False)

    def update_info(self):
        fg = "#dc2626" if self.flips <= 20 else "#0f172a"
        self.info.config(text=f"Lượt còn lại: {self.flips}", fg=fg)

    def end(self, won):
        self.locked = True
        text = "🎉 Chúc mừng! Bạn đã chiến thắng!" if won else "Hết lượt! Chúc bạn may mắn lần sau!"
        self.info.config(text=text, fg="#15803d" if won else "#b91c1c")


if __name__ == "__main__":
    root = tk.Tk()
    MemoryGame(root)
    root.mainloop()
