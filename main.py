# main.py
import tkinter as tk
from gui import App

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Encantamentos Minecraft - Check-in")
    root.geometry("800x600")  # Tamanho da janela
    root.resizable(False, False)  # Travar redimensionamento

    app = App(root)  # Inicializa a GUI
    root.mainloop()