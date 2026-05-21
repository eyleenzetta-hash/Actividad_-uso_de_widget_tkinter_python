import tkinter as Ventana
from tkinter import messagebox

# ---------- Paleta de colores ----------
COLOR_FONDO     = "#1E2A38"  # azul noche
COLOR_TARJETA   = "#F5F7FA"  # blanco hueso
COLOR_TEXTO     = "#2C3E50"  # gris azulado
COLOR_PRIMARIO  = "#4A90E2"  # azul suave
COLOR_ACENTO    = "#50C9BA"  # turquesa
COLOR_SECUNDARIO= "#F39C7A"  # coral suave

def inicio_sesion(dato):
    messagebox.showinfo(title="INICIO DE SESION", message="Se ha iniciado sesion con exito")
    print("Se ha iniciado la sesion del usuario")
    print("Usuario:", dato.get())

# crear la ventana
obj_ventana = Ventana.Tk()
obj_ventana.title("Inicio de sesion")
obj_ventana.geometry("800x800")
obj_ventana.config(bg=COLOR_FONDO)

# ---------- frame formulario ----------
frame_formulario = Ventana.Frame(obj_ventana, bg=COLOR_TARJETA, padx=24, pady=24)
frame_formulario.pack(pady=20)

estilo_label = {"bg": COLOR_TARJETA, "fg": COLOR_TEXTO, "font": ("Segoe UI", 10)}
estilo_entry = {"bg": "white", "fg": COLOR_TEXTO, "relief": "flat",
                "highlightthickness": 1, "highlightbackground": COLOR_PRIMARIO}

# usuario
label_usuario = Ventana.Label(frame_formulario, text="¿Cual es tu nombre de usuario?", **estilo_label)
label_usuario.pack(anchor="w", pady=(0, 4))
entry_usuario = Ventana.Entry(frame_formulario, **estilo_entry)
entry_usuario.pack(fill="x", pady=(0, 10))

# contraseña
label_contraseña = Ventana.Label(frame_formulario, text="¿Cual es tu contraseña?", **estilo_label)
label_contraseña.pack(anchor="w", pady=(0, 4))
entry_contraseña = Ventana.Entry(frame_formulario, show="•", **estilo_entry)
entry_contraseña.pack(fill="x", pady=(0, 10))

# genero
label_genero = Ventana.Label(frame_formulario, text="Seleccione su genero", **estilo_label)
label_genero.pack(anchor="w", pady=(0, 4))
opcion = Ventana.IntVar()
estilo_radio = {"bg": COLOR_TARJETA, "fg": COLOR_TEXTO,
                "activebackground": COLOR_TARJETA, "selectcolor": COLOR_ACENTO}
Ventana.Radiobutton(frame_formulario, text="Masculino", variable=opcion, value=1, **estilo_radio).pack(anchor="w")
Ventana.Radiobutton(frame_formulario, text="Femenino",  variable=opcion, value=2, **estilo_radio).pack(anchor="w")

# menubutton
menubutton = Ventana.Menubutton(frame_formulario, text="Seleccione su ciudad de preferencia (haga clic aqui)",
                                bg=COLOR_PRIMARIO, fg="white", activebackground=COLOR_ACENTO,
                                activeforeground="white", relief="flat", padx=10, pady=6)
menubutton.pack(pady=10, fill="x")
menu = Ventana.Menu(menubutton, tearoff=0, bg=COLOR_TARJETA, fg=COLOR_TEXTO)
menubutton.config(menu=menu)
menu.add_command(label="Tokio")
menu.add_command(label="Roma")
menu.add_command(label="Medellin")

# listbox
label_lenguaje = Ventana.Label(frame_formulario, text="¿Cual es su pais de preferencia para viajar?", **estilo_label)
label_lenguaje.pack(anchor="w", pady=(0, 4))
lista = Ventana.Listbox(frame_formulario, width=10, height=3,
                        bg="white", fg=COLOR_TEXTO,
                        selectbackground=COLOR_PRIMARIO, selectforeground="white",
                        relief="flat", highlightthickness=1, highlightbackground=COLOR_PRIMARIO)
lista.pack(pady=(0, 10))
lista.insert(1, "Japon")
lista.insert(2, "Italia")
lista.insert(3, "Colombia")

# checkbutton
checkbutton_termino = Ventana.BooleanVar()
Ventana.Checkbutton(frame_formulario, text="¿Acepto terminos y condiciones?",
                    variable=checkbutton_termino,
                    bg=COLOR_TARJETA, fg=COLOR_TEXTO,
                    activebackground=COLOR_TARJETA, selectcolor=COLOR_ACENTO).pack(anchor="w", pady=4)

# message
mensaje = Ventana.Message(frame_formulario, text="Complete el formulario para registrarse en el sistema",
                          bg=COLOR_TARJETA, fg=COLOR_TEXTO, width=320)
mensaje.pack(pady=6)

# button
boton_inicio = Ventana.Button(frame_formulario, text="Iniciar Sesion",
                              command=lambda: inicio_sesion(entry_usuario),
                              bg=COLOR_PRIMARIO, fg="white",
                              activebackground=COLOR_ACENTO, activeforeground="white",
                              relief="flat", padx=20, pady=8, font=("Segoe UI", 10, "bold"),
                              cursor="hand2")
boton_inicio.pack(pady=10)


obj_ventana.mainloop()