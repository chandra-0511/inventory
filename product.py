from tkinter import Toplevel, Label


class productClass:
    def __init__(self, root):
        self.root = root
        self.root.title('Product')
        Label(self.root, text='Product Module (placeholder)').pack(padx=20, pady=20)
