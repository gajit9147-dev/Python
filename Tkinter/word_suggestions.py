import tkinter as tk
from tkinter import ttk


DEFAULT_WORDS = (
    "apple",
    "application",
    "apartment",
    "banana",
    "bank",
    "beautiful",
    "book",
    "car",
    "cat",
    "computer",
    "data",
    "database",
    "hello",
    "help",
    "python",
    "recommend",
    "recommendation",
    "system",
    "type",
    "typing",
    "word",
)


def get_word_suggestions(text, words=DEFAULT_WORDS, limit=8):
    prefix = text.strip().lower()
    if not prefix:
        return []

    matches = [
        word
        for word in words
        if word.lower().startswith(prefix)
    ]
    return matches[:limit]


class WordSuggestionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Word-by-Word Recommendations")
        self.root.minsize(width=400, height=300)

        main = ttk.Frame(root, padding=20)
        main.pack(fill="both", expand=True)

        ttk.Label(main, text="Type a word:").pack(anchor="w")
        self.entry = ttk.Entry(main)
        self.entry.pack(fill="x", pady=(5, 10))
        self.entry.bind("<KeyRelease>", self.update_suggestions)
        self.entry.bind("<Return>", self.accept_selected)
        self.entry.bind("<Tab>", self.accept_selected)
        self.entry.bind("<Down>", self.move_selection)
        self.entry.focus()

        ttk.Label(main, text="Recommendations:").pack(anchor="w")
        self.listbox = tk.Listbox(main, height=8)
        self.listbox.pack(fill="both", expand=True, pady=(5, 0))
        self.listbox.bind("<Double-Button-1>", self.accept_selected)

    def update_suggestions(self, event=None):
        if event and event.keysym in {"Down", "Up", "Return", "Tab"}:
            return

        typed_text = self.entry.get()
        self.listbox.delete(0, tk.END)
        for word in get_word_suggestions(typed_text):
            self.listbox.insert(tk.END, word)

        if self.listbox.size():
            self.listbox.selection_set(0)
            self.listbox.activate(0)

    def move_selection(self, event=None):
        if not self.listbox.size():
            return "break"

        current = self.listbox.curselection()
        next_index = 0 if not current else (current[0] + 1) % self.listbox.size()
        self.listbox.selection_clear(0, tk.END)
        self.listbox.selection_set(next_index)
        self.listbox.activate(next_index)
        return "break"

    def accept_selected(self, event=None):
        if not self.listbox.size():
            return "break"

        selected = self.listbox.curselection()
        if not selected:
            selected = (0,)

        word = self.listbox.get(selected[0])
        self.entry.delete(0, tk.END)
        self.entry.insert(0, word)
        self.listbox.delete(0, tk.END)
        return "break"


def main():
    root = tk.Tk()
    WordSuggestionApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
