# app_ctk.py

import customtkinter as ctk

from logica import (
    buscar_estudiante,
    validar_nota,
    validar_asistencia,
    calcular_estado,
    ASIGNATURAS
)

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.title("Sistema Académico")
app.geometry("500x550")


def habilitar_formulario(estado):

    widgets = [
        combo_materia,
        n1,
        n2,
        n3,
        entry_asis,
        btn_calcular
    ]

    for w in widgets:
        w.configure(state=estado)


def buscar():

    doc = entry_doc.get()

    estudiante = buscar_estudiante(doc)

    if estudiante:
        entry_nombre.configure(state="normal")
        entry_nombre.delete(0, "end")
        entry_nombre.insert(0, estudiante)
        entry_nombre.configure(state="disabled")

        habilitar_formulario("normal")

        lbl_resultado.configure(
            text="Estudiante encontrado",
            text_color="green"
        )

    else:
        lbl_resultado.configure(
            text="Estudiante no encontrado",
            text_color="red"
        )

        habilitar_formulario("disabled")


def calcular():

    notas = [n1.get(), n2.get(), n3.get()]
    asistencia = entry_asis.get()

    for nota in notas:
        if not validar_nota(nota):
            lbl_resultado.configure(
                text="Notas inválidas",
                text_color="orange"
            )
            return

    if not validar_asistencia(asistencia):
        lbl_resultado.configure(
            text="Asistencia inválida",
            text_color="orange"
        )
        return

    notas_float = [float(x) for x in notas]

    promedio, mensaje, color = calcular_estado(
        notas_float,
        float(asistencia)
    )

    lbl_resultado.configure(
        text=f"Promedio: {promedio:.2f}\n{mensaje}",
        text_color=color
    )


def limpiar():

    entry_doc.delete(0, "end")

    entry_nombre.configure(state="normal")
    entry_nombre.delete(0, "end")
    entry_nombre.configure(state="disabled")

    combo_materia.set(ASIGNATURAS[0])

    n1.delete(0, "end")
    n2.delete(0, "end")
    n3.delete(0, "end")

    entry_asis.delete(0, "end")

    lbl_resultado.configure(text="")

    habilitar_formulario("disabled")


# COMPONENTES

ctk.CTkLabel(app, text="Documento").pack(pady=5)

entry_doc = ctk.CTkEntry(app)
entry_doc.pack()

btn_buscar = ctk.CTkButton(
    app,
    text="Buscar Estudiante",
    command=buscar
)
btn_buscar.pack(pady=10)

ctk.CTkLabel(app, text="Nombre").pack()

entry_nombre = ctk.CTkEntry(app, state="disabled")
entry_nombre.pack()

ctk.CTkLabel(app, text="Materia").pack(pady=5)

combo_materia = ctk.CTkComboBox(
    app,
    values=ASIGNATURAS,
    state="disabled"
)
combo_materia.pack()

frame_notas = ctk.CTkFrame(app)
frame_notas.pack(pady=10)

n1 = ctk.CTkEntry(frame_notas, width=60, state="disabled")
n1.pack(side="left", padx=5)

n2 = ctk.CTkEntry(frame_notas, width=60, state="disabled")
n2.pack(side="left", padx=5)

n3 = ctk.CTkEntry(frame_notas, width=60, state="disabled")
n3.pack(side="left", padx=5)

ctk.CTkLabel(app, text="Asistencia").pack()

entry_asis = ctk.CTkEntry(app, state="disabled")
entry_asis.pack()

btn_calcular = ctk.CTkButton(
    app,
    text="Calcular",
    command=calcular,
    state="disabled"
)
btn_calcular.pack(pady=10)

lbl_resultado = ctk.CTkLabel(
    app,
    text="",
    font=("Arial", 16, "bold")
)
lbl_resultado.pack(pady=10)

btn_limpiar = ctk.CTkButton(
    app,
    text="Nuevo",
    command=limpiar
)
btn_limpiar.pack(pady=10)

app.mainloop()
