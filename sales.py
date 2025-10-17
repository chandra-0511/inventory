from tkinter import Toplevel, Label


class salesClass:
    def __init__(self, root):
        self.root = root
        self.root.title('Sales')
        Label(self.root, text='Sales Module (placeholder)').pack(padx=20, pady=20)
