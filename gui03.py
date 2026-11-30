import tkinter as tlgit push
form tlgit import ttk

ventana = tk.Tk()  # ventana principal
ventana.title("formulario con grid")
marco = ttk.Frame(ventana,)

ttk.Label(marco, text="Correo:").grid(row=0, column=0, padx=5, pady=6)  # Etiqueta para el correo

correo = ttk.Entry(marco, width=28)  # Capturar correo
correo.grid(row=0, column=1, padx=5, pady=6)  # Empaquetar el campo de entrada

ttk.Button(marco, text="Aceptar").grid(row=1, column=1, sticky="e")  # Botón de aceptar

ventana.mainloop()
