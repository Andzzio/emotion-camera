import tkinter as tk
from tkinter import ttk
import cv2
from PIL import Image, ImageTk, ImageOps

class Window(tk.Tk):
    def __init__(self, title, geometry):
        super().__init__()
        self.title(title)
        self.geometry(geometry)
        self.resizable(False, False)
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        self._camera_on = False
        self._capture = None
        self._setupFrames()
        self._setupWidgets()
        self._setupStyle()
    def _setupFrames(self):
        self._frame = ttk.Frame(self)
        self._frame.grid(row=0, column=0, sticky="nsew")
        #FILAS
        self._frame.rowconfigure(0, weight=5)
        self._frame.rowconfigure(1, weight=1)
        #COLUMNAS
        self._frame.columnconfigure(0, weight=1)
        self._frame.columnconfigure(1, weight=1)
    def _setupWidgets(self):
        #LABEL PARA LA CÁMARA
        self._camera = ttk.Label(self._frame, text="CAMERA", anchor="center")
        #BOTON PARA PRENDER Y APAGAR LA CÁMARA
        self._on = ttk.Button(self._frame, text="ON", command=self._turn_on_camera)
        self._off = ttk.Button(self._frame, text="OFF", command=self._turn_off_camera)
        #INIT
        self._camera.grid(row=0, column=0, sticky="nsew", columnspan=2)
        self._on.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
        self._off.grid(row=1, column=1, sticky="nsew", padx=5, pady=5)
    def _setupStyle(self):
        self._style = ttk.Style()
        self._style.configure("TButton", relief="flat", font=("Arial 12 bold"), background="#2B3468")
        self._style.configure("TLabel", background="#1F1F1F", foreground="#FFFFFF", font=("Arial 24 bold"))
        self._style.configure("TFrame", background="#2B3468")
    def _turn_on_camera(self):
        if not self._camera_on:
            self._camera_on = True
            self._capture = cv2.VideoCapture(0)
            self._update_camera()
    def _turn_off_camera(self):
        self._camera_on = False
        if self._capture:
            self._capture.release()
            self._capture = None
        self._camera.configure(image="", text="CAMERA", anchor="center")
    def _update_camera(self):
        if self._camera_on and self._capture.isOpened():
            scc, frame = self._capture.read()
            if scc:
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                img = Image.fromarray(frame)
                img = img.resize((600, 350))
                imgtk = ImageTk.PhotoImage(image=img)
                self._camera.imgtk = imgtk
                self._camera.configure(image=imgtk, text="")
            self.after(10, self._update_camera)
            
    def Run(self):
        self.mainloop()