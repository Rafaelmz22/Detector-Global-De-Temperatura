from datetime import datetime
import tkinter as tk
import requests 
raiz = tk.Tk()

#TIEMPO EN VIVO
ahora = datetime.now()  # hora actual

#CARACTERISTICAS DE LA RAIZ
raiz.title("Detector de temperatura global")
raiz.config(bg="white",bd=20,relief="solid")

#CREACION DE LA VARIABLES DE LAS FUNCIONES
miNombre = tk.StringVar()
miCorreo = tk.StringVar()
miContraseña = tk.StringVar()
GENERO = tk.IntVar()

celcius = tk.IntVar()
farenheit = tk.IntVar()
kelvin = tk.IntVar()


#CREAR FRAME
mi_frame = tk.Frame()
mi_frame.pack()
mi_frame.config(width=1500, height= 1500, bg= "gray11", bd=11,relief="sunken")
mi_frame.config(cursor="")

mi_imagen_templado = tk.PhotoImage(file="templado.png").subsample(x=2,y=2)
mi_imagen_sol = tk.PhotoImage(file="sol.png").subsample(x=2,y=2)
mi_imagen_frio = tk.PhotoImage(file="frio.png").subsample(x=2,y=2)


#---------------------LABELS------------------------
#TITULO
mi_titulo = tk.Label(mi_frame,text="Detector Global De Temperatura", fg= "black", font=("Times New Roman", 20))
mi_titulo.grid(row=0,column=0, pady=10,padx=10,columnspan=2)

#DATOS PERSONALES 
#nombre
mi_nombre = tk.Label(mi_frame,text="Nombre: ", fg= "black", font=("Times New Roman", 10))
mi_nombre.grid(row=2,column=0, padx=10, pady=10)

#correo
mi_correo = tk.Label(mi_frame,text="Correo: ", fg= "black", font=("Times New Roman", 10))
mi_correo.grid(row=3,column=0, padx=10, pady=10)

#contraseña
mi_contraseña = tk.Label(mi_frame,text="Contraseña: ", fg= "black", font=("Times New Roman", 10))
mi_contraseña.grid(row=4,column=0, padx=5, pady=5)

#COMENTARIO
mi_comment = tk.Label(mi_frame,text="Comentarios: ", fg= "black", font=("Times New Roman", 10))
mi_comment.grid(row=8,column=0, padx=10, pady=10)

#Cuidad
mi_ciudad = tk.Label(mi_frame,text="Escribe una ciudad:", fg= "black", font=("Times New Roman", 10))
mi_ciudad.grid(row=6,column=0, padx=5, pady=5,)

#IMAGEN 
mi_imagen_label = tk.Label(mi_frame, image =mi_imagen_templado)
mi_imagen_label.grid(row= 1, column=0, columnspan=2)

#----------------------ENTRY--------------------------
#AGREGAR ENTRY
mi_nombre_entry = tk.Entry(mi_frame, width=20, fg="black", bg= "white", font=("Times New Roman", 10),textvariable=miNombre)
mi_nombre_entry.grid(row=2,column=1, padx=10, pady=10)

mi_correo_entry = tk.Entry(mi_frame, width=20, fg="black", bg= "white", font=("Times New Roman", 10),textvariable=miCorreo)
mi_correo_entry.grid(row=3,column=1, padx=10, pady=10)

mi_contraseña_entry = tk.Entry(mi_frame, width=20, fg="black", bg= "white", font=("Times New Roman", 10),textvariable=miContraseña)
mi_contraseña_entry.grid(row=4,column=1, padx=10, pady=5)
mi_contraseña_entry.config(show="*")

mi_comment_entry = tk.Text(mi_frame,width=20, height=2, fg="black", bg= "white", font=("Times New Roman", 10))
mi_comment_entry.grid(row=8,column=1, padx=5, pady=5)

mi_ciudad_entry = tk.Entry(mi_frame,width=30, fg="black", bg= "white", font=("Times New Roman", 10))
mi_ciudad_entry.grid(row=6,column=1, padx=10, pady=5)
#---------------------------------------------------------------------------------

#FUNCION PARA EL BOTON ENVIAR
def codigo_boton():
    miNombre.set("")
    miCorreo.set("")
    miContraseña.set("")
    mi_comment_entry.delete(1.0, tk.END) # Elimina desde la linea 1 y caracter 0
    GENERO.set(0)
    mi_ciudad_entry.delete(0,tk.END) # Elimina desde el caracter 0
    resultado_label.config(text="Resultado")
    mi_imagen_label.config(image=mi_imagen_templado)

    celcius.set(0)
    farenheit.set(0)
    kelvin.set(0)

#---------------------------------------------------------------------------------
#CREACION DEL BOTON ENVIAR
enviar = tk.Button(mi_frame, text="Enviar",width= 8, height=1 ,font=("Times New Roman", 10), command=codigo_boton) 
enviar.grid(row=10,column=0, padx=10, pady=5,columnspan=2,)
#---------------------------------------------------------------------------------
#OBTENER TEMPERATURA
def obtener_temperatura(ciudad):

    API_KEY = "35bfb62f9c07521e6f2f8a3655472fa5"
    URL = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric"

    respuesta = requests.get(URL)
    datos = respuesta.json()
    
    if respuesta.status_code == 200:
        temperatura_celsius = datos["main"]["temp"]
        temperatura_kelvin = temperatura_celsius + 273.15
        temperatura_farenheit = (temperatura_celsius * 9/5) + 32 
        
        return temperatura_celsius, temperatura_kelvin, temperatura_farenheit
    else:
        return None
#---------------------------------------------------------------------------------

def boton_resultado():
    # DESDUES DEL BOTON RECOGE LA INFO Y CAMBIA LA CONFIG DE UN LABEL
    ciudad = mi_ciudad_entry.get()
    resultado = obtener_temperatura(ciudad)
    
    if resultado:
        temp_c, temp_k, temp_f = resultado
        
        texto = f"Temperatura de {ciudad}: "
        
        if celcius.get():
            texto += f"{temp_c}°C| "
        if farenheit.get():
            texto += f"{temp_f}°F| "
        if kelvin.get():
            texto += f"{temp_k}°K| "
        
        # si no selecciona nada
        if not (celcius.get() or farenheit.get() or kelvin.get()):
            texto += f"{temp_c}°C| {temp_f}°F| {temp_k}°K|"
        
        resultado_label.config(text=texto)

#-----------------IMAGENES---------------

    if resultado:
        if temp_c < 12:
            mi_imagen_label.config(image=mi_imagen_frio)
            mi_imagen_label.image = mi_imagen_frio  # Esto se necesita para que actualizw
        elif temp_c < 25:
            mi_imagen_label.config(image=mi_imagen_templado)
            mi_imagen_label.image = mi_imagen_templado
        else:
             mi_imagen_label.config(image=mi_imagen_sol)
             mi_imagen_label.image = mi_imagen_sol
    
    else:
        resultado_label.config(text="ERROR")
#---------------------------------------------------------------------------------

#CREACION BOTON RESULTADO
resultado_label = tk.Button(mi_frame, text=f"Resultado", font=("Times New Roman", 10),command=boton_resultado)
resultado_label.grid(row=7, column=0,columnspan=2,padx=10,pady=10)

#---------------------------------------------------------------------------------
    
#----------------ACTUALIZAR EL TIEMPO-------------- 
def actualizar_hora():
    ahora = datetime.now()
    tiempo.config(text=f"Hora actual: {ahora.strftime('%H:%M:%S')}")
    tiempo.after(1000, actualizar_hora)  # se actualiza cada segundo

tiempo = tk.Label(mi_frame, fg="black", font=("Times New Roman", 10))
tiempo.grid(row=10,column=0, padx=5, pady=5,)
actualizar_hora()

#-------------------CHECK BUTON------------------------------
#CREACION DE CHECKBUTTON

temperatura = tk.Label(mi_frame,text="Temperatura", fg= "black", font=("Times New Roman", 10))
temperatura.grid(row=5,column=2, padx=5, pady=5,)

check_celcius = tk.Checkbutton(mi_frame,text="°Celcuis",variable=celcius,command=boton_resultado)
check_celcius.grid(row=6,column=2, padx=5, pady=5,)
check_farenheit = tk.Checkbutton(mi_frame,text="°Farenheit",variable=farenheit,command=boton_resultado)
check_farenheit.grid(row=7,column=2, padx=5, pady=5,)
check_kelvin = tk.Checkbutton(mi_frame,text="°Kelvin",variable=kelvin,command=boton_resultado)
check_kelvin.grid(row=8,column=2, padx=5, pady=5,)
#---------------------------------------------------------------------------------

#-------------------RADIO BUTON------------------------------
#CREACION DEL RADIOBUTTON

#GENERO
genero = tk.Label(mi_frame, text="Selecciona tu genero",fg= "black", font=("Times New Roman", 10))
genero.grid(row=0,column=2, padx=5, pady=5,)

#RADIOBUTTON
genero1 = tk.Radiobutton(mi_frame,text="Femenino",font=("Times New Roman", 10),variable=GENERO, value=1)
genero1.grid(row=1,column=2, padx=5, pady=5,)

genero2 = tk.Radiobutton(mi_frame,text="Masculino",font=("Times New Roman", 10),variable=GENERO, value=2)
genero2.grid(row=2,column=2, padx=5, pady=5,)

genero3 = tk.Radiobutton(mi_frame,text="Otro",font=("Times New Roman", 10),variable=GENERO, value=3)
genero3.grid(row=3,column=2, padx=5, pady=5,)
#---------------------------------------------------------------------------------

#MAINLOOP AL FINAL SIEMPRE
raiz.mainloop()