from tkinter import Toplevel, Label


class categoryClass:
    def __init__(self, root):
        self.root = root
        self.root.title('Category')
        Label(self.root, text='Category Module (placeholder)').pack(padx=20, pady=20)
