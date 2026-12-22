
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
import os


class PyTextEditor:

    def __init__(self, root):
        self.root = root
        self.current_file = None
        self.dirty = False
        self.font_size = 12
        self.word_wrap = True
        self.dark_mode = False

        self.root.title("PyText Editor - Untitled")
        self.root.geometry("1050x700")
        self.root.minsize(650, 400)
        # Set application icon
        icon_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "pytext.ico"
        )

        if os.path.exists(icon_path):
            self.root.iconbitmap(icon_path)

        self.setup_interface()
        self.create_menu()
        self.create_shortcuts()

        self.root.protocol("WM_DELETE_WINDOW", self.exit_editor)

        self.update_status()
        self.update_title()

    # =====================================
    # INTERFACE
    # =====================================

    def setup_interface(self):

        # Professional toolbar
        self.create_toolbar()

        # Main frame
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(fill="both", expand=True)

        # Text area
        self.text_area = tk.Text(
            self.main_frame,
            font=("Consolas", self.font_size),
            wrap="word",
            undo=True,
            maxundo=-1,
            padx=12,
            pady=12,
            borderwidth=0,
            insertwidth=2
        )

        self.text_area.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        # Vertical scrollbar
        self.v_scroll = ttk.Scrollbar(
            self.main_frame,
            orient="vertical",
            command=self.text_area.yview
        )

        self.v_scroll.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        # Horizontal scrollbar
        self.h_scroll = ttk.Scrollbar(
            self.main_frame,
            orient="horizontal",
            command=self.text_area.xview
        )

        self.h_scroll.grid(
            row=1,
            column=0,
            sticky="ew"
        )

        self.text_area.configure(
            yscrollcommand=self.v_scroll.set,
            xscrollcommand=self.h_scroll.set
        )

        self.main_frame.grid_rowconfigure(0, weight=1)
        self.main_frame.grid_columnconfigure(0, weight=1)

        # Status bar
        self.status_bar = tk.Label(
            self.root,
            text="Ready",
            anchor="w",
            padx=10,
            pady=5,
            relief="sunken"
        )

        self.status_bar.pack(
            side="bottom",
            fill="x"
        )

        # Detect document changes
        self.text_area.bind(
            "<<Modified>>",
            self.on_modified
        )

        self.text_area.bind(
            "<KeyRelease>",
            self.update_status
        )

        self.text_area.bind(
            "<ButtonRelease-1>",
            self.update_status
        )

        self.apply_theme()

    # =====================================
    # PROFESSIONAL TOOLBAR
    # =====================================

    def create_toolbar(self):

        toolbar = tk.Frame(
            self.root,
            bg="#E8E8E8",
            height=45,
            padx=5,
            pady=5
        )

        toolbar.pack(side="top", fill="x")
        toolbar.pack_propagate(False)

        self.toolbar = toolbar

        buttons = [
            ("New", self.new_file),
            ("Open", self.open_file),
            ("Save", self.save_file),
            ("Undo", self.undo),
            ("Redo", self.redo),
            ("Cut", lambda: self.text_area.event_generate("<<Cut>>")),
            ("Copy", lambda: self.text_area.event_generate("<<Copy>>")),
            ("Paste", lambda: self.text_area.event_generate("<<Paste>>")),
            ("Find", self.find_dialog),
            ("Theme", self.toggle_theme)
        ]

        for label, command in buttons:
            button = tk.Button(
                toolbar,
                text=label,
                command=command,
                font=("Segoe UI", 9),
                bg="#F7F7F7",
                fg="#222222",
                activebackground="#D5E5F5",
                relief="flat",
                padx=10,
                pady=5,
                cursor="hand2"
            )

            button.pack(
                side="left",
                padx=2
            )

    # =====================================
    # MENU BAR
    # =====================================

    def create_menu(self):

        menu_bar = tk.Menu(self.root)

        # FILE MENU
        file_menu = tk.Menu(menu_bar, tearoff=0)

        file_menu.add_command(
            label="New",
            accelerator="Ctrl+N",
            command=self.new_file
        )

        file_menu.add_command(
            label="Open...",
            accelerator="Ctrl+O",
            command=self.open_file
        )

        file_menu.add_command(
            label="Save",
            accelerator="Ctrl+S",
            command=self.save_file
        )

        file_menu.add_command(
            label="Save As...",
            accelerator="Ctrl+Shift+S",
            command=self.save_as
        )

        file_menu.add_separator()

        file_menu.add_command(
            label="Exit",
            command=self.exit_editor
        )

        menu_bar.add_cascade(
            label="File",
            menu=file_menu
        )

        # EDIT MENU
        edit_menu = tk.Menu(menu_bar, tearoff=0)

        edit_menu.add_command(
            label="Undo",
            accelerator="Ctrl+Z",
            command=self.undo
        )

        edit_menu.add_command(
            label="Redo",
            accelerator="Ctrl+Y",
            command=self.redo
        )

        edit_menu.add_separator()

        edit_menu.add_command(
            label="Cut",
            accelerator="Ctrl+X",
            command=lambda: self.text_area.event_generate("<<Cut>>")
        )

        edit_menu.add_command(
            label="Copy",
            accelerator="Ctrl+C",
            command=lambda: self.text_area.event_generate("<<Copy>>")
        )

        edit_menu.add_command(
            label="Paste",
            accelerator="Ctrl+V",
            command=lambda: self.text_area.event_generate("<<Paste>>")
        )

        edit_menu.add_command(
            label="Select All",
            accelerator="Ctrl+A",
            command=self.select_all
        )

        menu_bar.add_cascade(
            label="Edit",
            menu=edit_menu
        )

        # SEARCH MENU
        search_menu = tk.Menu(menu_bar, tearoff=0)

        search_menu.add_command(
            label="Find...",
            accelerator="Ctrl+F",
            command=self.find_dialog
        )

        search_menu.add_command(
            label="Replace...",
            accelerator="Ctrl+H",
            command=self.replace_dialog
        )

        menu_bar.add_cascade(
            label="Search",
            menu=search_menu
        )

        # VIEW MENU
        view_menu = tk.Menu(menu_bar, tearoff=0)

        view_menu.add_command(
            label="Increase Font Size",
            accelerator="Ctrl++",
            command=lambda: self.change_font(1)
        )

        view_menu.add_command(
            label="Decrease Font Size",
            accelerator="Ctrl+-",
            command=lambda: self.change_font(-1)
        )

        view_menu.add_command(
            label="Reset Font Size",
            command=self.reset_font
        )

        view_menu.add_separator()

        view_menu.add_command(
            label="Toggle Word Wrap",
            command=self.toggle_wrap
        )

        view_menu.add_command(
            label="Toggle Dark Mode",
            command=self.toggle_theme
        )

        menu_bar.add_cascade(
            label="View",
            menu=view_menu
        )

        # HELP MENU
        help_menu = tk.Menu(menu_bar, tearoff=0)

        help_menu.add_command(
            label="About PyText Editor",
            command=self.about
        )

        menu_bar.add_cascade(
            label="Help",
            menu=help_menu
        )

        self.root.config(menu=menu_bar)

    # =====================================
    # KEYBOARD SHORTCUTS
    # =====================================

    def create_shortcuts(self):

        shortcuts = {
            "<Control-n>": self.new_file,
            "<Control-o>": self.open_file,
            "<Control-s>": self.save_file,
            "<Control-Shift-S>": self.save_as,
            "<Control-f>": self.find_dialog,
            "<Control-h>": self.replace_dialog,
            "<Control-a>": self.select_all,
            "<Control-plus>": lambda: self.change_font(1),
            "<Control-equal>": lambda: self.change_font(1),
            "<Control-minus>": lambda: self.change_font(-1),
        }

        for key, function in shortcuts.items():
            self.root.bind(
                key,
                lambda event, func=function: self.run_shortcut(func)
            )

    def run_shortcut(self, function):
        function()
        return "break"

    # =====================================
    # FILE OPERATIONS
    # =====================================

    def ask_save(self):

        if not self.dirty:
            return True

        answer = messagebox.askyesnocancel(
            "Unsaved Changes",
            "Do you want to save your changes?"
        )

        if answer is None:
            return False

        if answer:
            return self.save_file()

        return True

    def new_file(self):

        if not self.ask_save():
            return

        self.text_area.delete("1.0", "end")
        self.current_file = None
        self.dirty = False

        self.text_area.edit_reset()
        self.text_area.edit_modified(False)

        self.update_title()
        self.update_status()

    def open_file(self):

        if not self.ask_save():
            return

        path = filedialog.askopenfilename(
            title="Open File",
            filetypes=[
                ("Text Files", "*.txt"),
                ("Python Files", "*.py"),
                ("All Files", "*.*")
            ]
        )

        if not path:
            return

        try:
            with open(path, "r", encoding="utf-8") as file:
                content = file.read()

            self.text_area.delete("1.0", "end")
            self.text_area.insert("1.0", content)

            self.current_file = path
            self.dirty = False

            self.text_area.edit_reset()
            self.text_area.edit_modified(False)

            self.update_title()
            self.update_status()

        except (OSError, UnicodeError) as error:
            messagebox.showerror(
                "Open Error",
                str(error)
            )

    def save_file(self):

        if self.current_file is None:
            return self.save_as()

        return self.write_file(self.current_file)

    def save_as(self):

        path = filedialog.asksaveasfilename(
            title="Save File As",
            defaultextension=".txt",
            filetypes=[
                ("Text Files", "*.txt"),
                ("Python Files", "*.py"),
                ("All Files", "*.*")
            ]
        )

        if not path:
            return False

        return self.write_file(path)

    def write_file(self, path):

        try:
            content = self.text_area.get(
                "1.0",
                "end-1c"
            )

            with open(path, "w", encoding="utf-8", newline="") as file:
                file.write(content)

            self.current_file = path
            self.dirty = False

            self.text_area.edit_modified(False)

            self.update_title()
            self.update_status()

            self.status_bar.config(
                text=f"Saved successfully: {os.path.basename(path)}"
            )

            return True

        except OSError as error:

            messagebox.showerror(
                "Save Error",
                str(error)
            )

            return False

    # =====================================
    # EDIT OPERATIONS
    # =====================================

    def undo(self):

        try:
            self.text_area.edit_undo()
        except tk.TclError:
            pass

        self.update_status()

    def redo(self):

        try:
            self.text_area.edit_redo()
        except tk.TclError:
            pass

        self.update_status()

    def select_all(self):

        self.text_area.tag_add(
            "sel",
            "1.0",
            "end-1c"
        )

        self.text_area.mark_set(
            "insert",
            "1.0"
        )

        self.text_area.see("insert")

        return "break"

    # =====================================
    # FIND TEXT
    # =====================================

    def find_dialog(self):

        window = tk.Toplevel(self.root)
        window.title("Find Text")
        window.geometry("380x150")
        window.resizable(False, False)
        window.transient(self.root)

        tk.Label(
            window,
            text="Enter text to find:"
        ).pack(pady=(15, 5))

        entry = tk.Entry(window, width=35)
        entry.pack(pady=5)
        entry.focus_set()

        def find_next():

            word = entry.get()

            if not word:
                return

            start = self.text_area.index("insert")

            position = self.text_area.search(
                word,
                start,
                stopindex="end",
                nocase=True
            )

            if not position:
                position = self.text_area.search(
                    word,
                    "1.0",
                    stopindex=start,
                    nocase=True
                )

            self.text_area.tag_remove(
                "found",
                "1.0",
                "end"
            )

            if position:

                end = f"{position}+{len(word)}c"

                self.text_area.tag_add(
                    "found",
                    position,
                    end
                )

                self.text_area.tag_config(
                    "found",
                    background="#FFD54F",
                    foreground="#000000"
                )

                self.text_area.mark_set(
                    "insert",
                    end
                )

                self.text_area.see(position)
                self.text_area.focus_set()

            else:

                messagebox.showinfo(
                    "Find",
                    "No matching text found.",
                    parent=window
                )

        tk.Button(
            window,
            text="Find Next",
            command=find_next,
            width=15
        ).pack(pady=10)

        entry.bind("<Return>", lambda event: find_next())

    # =====================================
    # REPLACE TEXT
    # =====================================

    def replace_dialog(self):

        window = tk.Toplevel(self.root)
        window.title("Find and Replace")
        window.geometry("400x210")
        window.resizable(False, False)
        window.transient(self.root)

        tk.Label(
            window,
            text="Find:"
        ).pack(pady=(12, 2))

        find_entry = tk.Entry(window, width=40)
        find_entry.pack()

        tk.Label(
            window,
            text="Replace with:"
        ).pack(pady=(10, 2))

        replace_entry = tk.Entry(window, width=40)
        replace_entry.pack()

        find_entry.focus_set()

        def replace_all():

            old = find_entry.get()
            new = replace_entry.get()

            if not old:
                messagebox.showwarning(
                    "Warning",
                    "Enter text to find.",
                    parent=window
                )
                return

            count = 0
            start = "1.0"

            self.text_area.tag_remove(
                "found",
                "1.0",
                "end"
            )

            while True:

                position = self.text_area.search(
                    old,
                    start,
                    stopindex="end",
                    nocase=True
                )

                if not position:
                    break

                end = f"{position}+{len(old)}c"

                self.text_area.delete(position, end)
                self.text_area.insert(position, new)

                count += 1

                start = f"{position}+{len(new)}c"

            messagebox.showinfo(
                "Replace",
                f"Replacement completed. {count} occurrence(s) replaced.",
                parent=window
            )

            self.update_status()

        tk.Button(
            window,
            text="Replace All",
            command=replace_all,
            width=18
        ).pack(pady=15)

    # =====================================
    # VIEW OPTIONS
    # =====================================

    def change_font(self, amount):

        self.font_size += amount

        self.font_size = max(
            6,
            min(40, self.font_size)
        )

        self.text_area.config(
            font=("Consolas", self.font_size)
        )

    def reset_font(self):

        self.font_size = 12

        self.text_area.config(
            font=("Consolas", self.font_size)
        )

    def toggle_wrap(self):

        self.word_wrap = not self.word_wrap

        if self.word_wrap:

            self.text_area.config(wrap="word")
            self.h_scroll.grid_remove()

        else:

            self.text_area.config(wrap="none")
            self.h_scroll.grid()

    # =====================================
    # THEMES
    # =====================================

    def toggle_theme(self):

        self.dark_mode = not self.dark_mode
        self.apply_theme()

    def apply_theme(self):

        if self.dark_mode:

            background = "#1E1E1E"
            foreground = "#EAEAEA"
            status_bg = "#333333"
            status_fg = "#FFFFFF"
            cursor = "#FFFFFF"
            select_bg = "#365880"

        else:

            background = "#FFFFFF"
            foreground = "#222222"
            status_bg = "#EAEAEA"
            status_fg = "#222222"
            cursor = "#000000"
            select_bg = "#B7D7F5"

        self.root.configure(bg=status_bg)
        self.main_frame.configure(bg=background)

        self.text_area.configure(
            bg=background,
            fg=foreground,
            insertbackground=cursor,
            selectbackground=select_bg,
            selectforeground=foreground
        )

        self.status_bar.configure(
            bg=status_bg,
            fg=status_fg
        )
        if self.dark_mode:
            toolbar_bg = "#252526"
            button_bg = "#333333"
            button_fg = "#FFFFFF"
        else:
            toolbar_bg = "#E8E8E8"
            button_bg = "#F7F7F7"
            button_fg = "#222222"

        self.toolbar.configure(bg=toolbar_bg)

        for widget in self.toolbar.winfo_children():
            widget.configure(
                bg=button_bg,
                fg=button_fg,
                activebackground="#526D8A",
                activeforeground="#FFFFFF"
            )

    # =====================================
    # STATUS BAR
    # =====================================

    def update_status(self, event=None):

        position = self.text_area.index("insert")

        line, column = position.split(".")

        content = self.text_area.get(
            "1.0",
            "end-1c"
        )

        words = len(content.split())
        characters = len(content)

        self.status_bar.config(
            text=(
                f"Line: {line} | "
                f"Column: {int(column) + 1} | "
                f"Words: {words} | "
                f"Characters: {characters}"
            )
        )

    # =====================================
    # DOCUMENT TRACKING
    # =====================================

    def on_modified(self, event=None):

        if self.text_area.edit_modified():

            self.dirty = True
            self.update_title()

            self.text_area.edit_modified(False)

    def update_title(self):

        if self.current_file:

            filename = os.path.basename(
                self.current_file
            )

        else:

            filename = "Untitled"

        marker = " *" if self.dirty else ""

        self.root.title(
            f"PyText Editor - {filename}{marker}"
        )

    # =====================================
    # ABOUT
    # =====================================

    def about(self):

        messagebox.showinfo(
            "About PyText Editor",
            "PyText Editor\n\n"
            "Version: 1.0\n"
            "Developed using Python and Tkinter.\n\n"
            "A beginner desktop text editor project."
        )

    # =====================================
    # EXIT APPLICATION
    # =====================================

    def exit_editor(self):

        if self.ask_save():
            self.root.destroy()


# =====================================
# START APPLICATION
# =====================================

if __name__ == "__main__":

    root = tk.Tk()

    app = PyTextEditor(root)

    root.mainloop()
