# type ignore

import tkinter as tk 
import os 
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env")

usuario_correcto = os.getenv("app_user")
password_correcto = os.getenv("app_password")

print("usuario env", usuario_correcto)
print("password env", password_correcto)

def validar():
    usuario = entry_usuario.get()
    password = entry_password.get()

    if usuario == usuario_correcto and password == password_correcto:
        mensaje.config(text="Acceso correcto", fg="green")
    else:
      mensaje.config(text="usuario o contraseña incorrectos", fg="red")

ventana = tk.Tk()
ventana.title("Lobby")
ventana.geometry("800x700")

tk.Label(ventana, text="usuario").pack()
entry_usuario = tk.Entry(ventana)
entry_usuario.pack()

tk.Label(ventana, text="contraseña").pack()
entry_password = tk.Entry(ventana, show="*")
entry_password.pack()

tk.Button( ventana, text="ingresar", command=validar).pack()

mensaje = tk.Label(ventana, text="")
mensaje.pack()

ventana.mainloop()