from tkinter import Toplevel, Label


class supplierClass:
    def __init__(self, root):
        self.root = root
        self.root.title('Supplier')
        Label(self.root, text='Supplier Module (placeholder)').pack(padx=20, pady=20)
