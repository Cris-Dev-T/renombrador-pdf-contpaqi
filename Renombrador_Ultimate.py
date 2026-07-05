from tkinter import*
from PIL import ImageTk, Image
#FILEDIALOG SIRVE PARA ABRIR UN EXPLORADOR DE ARCHIVOS
from tkinter import messagebox,dialog, filedialog
import os
import fitz
from tkinter.ttk import Progressbar
import time
import datetime


raiz=Tk()
raiz.geometry("500x350")
raiz.resizable(width=False,height=False)
raiz.config(bg="grey")
raiz.title("Renombrador de archivos")


raiz.iconbitmap('C:\\Imagenes\\loro2.ico')

imagenFondo=PhotoImage(file="C:\\Imagenes\\fondo5.gif") 
colorEtiqueta=Label(raiz,image=imagenFondo) 
colorEtiqueta.place(x=0,y=0,relwidth=1,relheight=1) 
#**************************FUNCIONES*******************************



def obtenerRuta():
    rutaArchivo=filedialog.askdirectory(title="Abrir carpeta")
    rutaArchivo=rutaArchivo+'/'
    return rutaArchivo

def buscarCarpeta():
    try:
        rutaArchivo=obtenerRuta()
        number_of_files = len([item for item in os.listdir(rutaArchivo) if os.path.isfile(os.path.join(rutaArchivo, item))])
        miRuta.set(rutaArchivo)
        cantidadArchivos.configure(text="Cantidad de archivos: " + str(number_of_files))
    except:
         messagebox.showwarning('¡Atención!','No se puede acceder a la ruta')    
        
  



def mostrarNombreFecha():
    try:
        
        rutaArchivos=miRuta.get()
        nominas=os.listdir(rutaArchivos)

        for nomina in nominas:
            nominaPdf=rutaArchivos + nomina
            nominaAbierta=fitz.open(nominaPdf)
            pagina=nominaAbierta.load_page(0)
            textoLetrasNomina=pagina.get_text("text")#EXTRAE TODO EL STRING DEL DOCUMENTO
            numeroCaracteres=len(textoLetrasNomina)
            nombreUsuario=""


            for nombre in range(numeroCaracteres):
                if textoLetrasNomina[nombre]=="E" and textoLetrasNomina[nombre+1]=="j" and textoLetrasNomina[nombre+2]=="e" and textoLetrasNomina[nombre+3]=="r" and textoLetrasNomina[nombre+4]=="c" and textoLetrasNomina[nombre+5]=="i" and textoLetrasNomina[nombre+6]=="c" and textoLetrasNomina[nombre+7]=="i" and textoLetrasNomina[nombre+8]=="o":
                    nombreInicial=textoLetrasNomina[nombre-50:nombre]#INICIARA A REALIZAR UN SLICE 50 CARACTERES ANTES DE ENCONTRAR LA PALABRA EJERCICIO Y HASTA LLEGAR AL PRIMER CARACTER DE ESTE
                    posicionNombre=nombreInicial.index("-")
                    #print(posicionNombre)
                    nombreCliente=nombreInicial[posicionNombre+2:]
                    nombreCliente=nombreCliente.strip()
                    #print(nombreCliente)            

            for fecha in range(numeroCaracteres):
                if textoLetrasNomina[fecha]=="Q" and textoLetrasNomina[fecha+1]=="u" and textoLetrasNomina[fecha+2]=="i" and textoLetrasNomina[fecha+3]=="n" and textoLetrasNomina[fecha+4]=="c" and textoLetrasNomina[fecha+5]=="e" and textoLetrasNomina[fecha+6]=="n" and textoLetrasNomina[fecha+7]=="a" and textoLetrasNomina[fecha+8]=="l":
    
                    fechaNomina=textoLetrasNomina[fecha+9:fecha + 34]#AQUI SE OBTIENE UN NUEVO STRING  DESDE LA POSICION FECHA + 9 HASTA FECHA + 34
                   
                    nominaAbierta.close()
                    posicionFecha=fechaNomina.rfind('/')#BUSCAMOS LA ULTIMA COINCIDENCIA DE/ PARA COMENZAR A CORTAR EL STRING
                    anio=fechaNomina[posicionFecha+1:posicionFecha+5]
                    #print(anio)
                    mes=fechaNomina[posicionFecha-3:posicionFecha]
                    #print(mes)
                    dia=int(fechaNomina[posicionFecha-6:posicionFecha-4])
                    #print(dia)

                    if dia > 15: 
                        numeroQuincena="2"# DIA EN VALOR STRING
                    else:
                        numeroQuincena="1"    

                    if mes=='Ene':
                        mes='01'
                    elif mes=='Feb':
                        mes='02'  
                    elif mes=='Mar':
                        mes='03' 
                    elif mes=='Abr':
                        mes='04' 
                    elif mes=='May':
                        mes='05' 
                    elif mes=='Jun':
                        mes='06' 
                    elif mes=='Jul':
                        mes='07' 
                    elif mes=='Ago':
                        mes='08' 
                    elif mes=='Sep':
                        mes='O9' 
                    elif mes=='Oct':
                        mes='10' 
                    elif mes=='Nov':
                        mes='11' 
                    else:
                        mes='12'


            #DESPUES DE TRABAJAR CON LOS DOS FOR INTERNOS EN ESTE CASO EL DE LA FECHA NOS COLOCAMOS AFUERA DE ALGUNO DE LOS DOS FOR INTERNOS PERO AUN DENTRO DEL PRIMER FOR Y PROCEDEMOS A REALIZAR EL RENOMBRADO CN LAS SIGUIENTES INSTRUCCIONES
            nombreAnterior=rutaArchivos + nomina
            nombreFinalArchivo=rutaArchivos + mes +' '+ anio +' '+ nombreCliente +'('+ numeroQuincena +')' + ".pdf"
    
            #print(nombreAnterior)
            #print(nombreFinalArchivo)
            os.rename(nombreAnterior,nombreFinalArchivo)

            tareas=nominas
            tareaActual=0
            speed=1        
            tareas=len(nominas)
            for tareaActual in range(tareas):

                time.sleep(0.05)
                bar['value'] +=(speed/tareas)*100
                tareaActual += speed
                porcentaje.set(str(int((tareaActual/tareas)*100))+"%")
                texto.set(str(tareaActual) + "/" + str(tareas) + " Archivos completados")
                frame3.update_idletasks()

        messagebox.showinfo("Archivos renombrados","¡Proceso terminado exitosamente!")
    except:
        messagebox.showwarning("¡Advertencia","Asegurate de colocar una ruta valida")         
    


def salirAplicacion():
    valor=messagebox.askquestion('Salir','¿Deseas salir de la aplicación?')
    if valor=="yes":
        raiz.destroy()                 
    
#****************************************************************FRAME1*******
frame1=Frame(raiz)
colorEtiqueta=Label(frame1,image=imagenFondo) 
colorEtiqueta.place(x=0,y=0,relwidth=1,relheight=1) 
frame1.pack()



#Colocamos una etiqueta
rutaLabel=Label(frame1,text="Ruta de los archivos: ",font="Time 10")
rutaLabel.grid(row=0,column=3,sticky="w",padx=10,pady=10)


#***************************************FRAME 2************************************
frame2=Frame(raiz)
colorEtiqueta=Label(frame2,image=imagenFondo) 
colorEtiqueta.place(x=0,y=0,relwidth=1,relheight=1) 
frame2.pack()

miRuta=StringVar()

buscarBoton=Button(frame2,text="Buscar la carpeta",command=buscarCarpeta,font="Time 10")
buscarBoton.grid(row=0,column=0,sticky="e",padx=10,pady=10)

rutaSeleccionada=Entry(frame2,text="Carpeta seleccionada: ",font="Time 10",textvariable=miRuta)
rutaSeleccionada.grid(row=0,column=1,sticky="e",padx=10,pady=10)

cantidadArchivos=Label(frame2,text="Nro. de archivos en esta carpeta: ",fg = "blue",font="Time 10")
cantidadArchivos.grid(row=2,column=0,sticky="e", pady=10)

#*********************************************FRAME 3********************************
frame3=Frame(raiz)
colorEtiqueta=Label(frame3,image=imagenFondo) 
colorEtiqueta.place(x=0,y=0,relwidth=1,relheight=1) 
frame3.pack()

renombrarBoton=Button(frame3,text="Renombrar los archivos",font="Time 10",command=mostrarNombreFecha)
renombrarBoton.grid(row=0,column=1,pady=20)

porcentaje=StringVar()
texto=StringVar()

bar=Progressbar(frame3,orient=HORIZONTAL,length=300)
bar.grid(row=2,column=1,pady=10)

porcentajeLabel=Label(frame3,textvariable=porcentaje)
porcentajeLabel.grid(row=3,column=1)

tareaLabel=Label(frame3,textvariable=texto)
tareaLabel.grid(row=4,column=1)

salirBoton=Button(frame3,text="Salir de la aplicación",font="Time 10",command=salirAplicacion)
salirBoton.grid(row=5,column=1, pady=10)


raiz.mainloop()