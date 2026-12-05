import tkinter as tk
import calendar
ventana=tk.Tk()
ventana.title("calendario")
ventana.geometry("500x500")
entrada = tk.Entry(ventana)
entrada.grid()
def calendario_prueba():
    fila=1
    columna=0
    label1 = tk.Label(ventana,text = "")
    anio= int(entrada.get()) # variable que guarda el valor
    for mes in range(1,13):
        text_calendario=calendar.month(anio,mes)
        label2=tk.Label(ventana,text=text_calendario,justify="left",relief="groove",padx=20,pady=20)
        columna+=1
        if columna == 6:
            fila+=1
            columna=1
        label2.grid(row=fila,column=columna,padx=20,pady=20)

boton = tk.Button(ventana,text = "Calendario prueba",command = calendario_prueba)
boton.grid()

ventana.mainloop()