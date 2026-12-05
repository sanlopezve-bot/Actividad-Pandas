import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def apreciacion (calificacion):
    if calificacion>8.5:
        return "Excelente"
    elif calificacion >7.0:
        return "Buena"
    elif calificacion >5.0:
        return "Regular"
    elif calificacion >3.0:
        return "Mala"
    else:
        return "Pésima"   
        
#Lectura archivo .csv
peliculas=pd.read_csv("peliculas.csv")
#print (peliculas)

#DataFrame con titulo, género y calificación
DataFrame1=peliculas[["titulo","genero","calificacion"]]
#print(DataFrame1)

#Creación de nueva columna (conocer si una pelicula es menor a 1995) en el nuevo DataFrame
DataFrame1["clasica"]=np.where(peliculas["anio"]<1995, 'Si', 'No') 

#print(DataFrame1)
print(DataFrame1.info()) #conocer el tipo de datos en cada columna

#Creación de nueva columna
DataFrame1["apreciacion"]=DataFrame1["calificacion"].apply(apreciacion)
#print(DataFrame1)

#Exportar DataFrame
DataFrame1.to_csv("DataFrame.csv", index=False) #index=False elimina los indices generados automaticamente


#---------------ANALIZAR DATOS-----------------

#GRAFICA 1
CalificacionPorGenero=DataFrame1.groupby("genero")["calificacion"].mean() #agrupa por género, se eligen las calificaciones y se pide el promedio por .mean()
#print(CalificacionPorGenero)
CalificacionPorGenero.plot.bar(color="#86A653")

plt.title("Promedio por género") #titulo de la gráfica
plt.xlabel("GENEROS") #titulo en eje x
plt.ylabel("PROMEDIOS") #titulo en eje y

#Guardar primera gráfica
plt.savefig("generosCalificaciones.png",dpi=300,bbox_inches="tight") #guarda la grafica en formato .png con buena resolución y sin etiquetas cortadas
plt.show() #muestra la gráfica en pantalla
plt.close() #Se cierra para continuar con la siguiente figura o gráfica

#GRAFICA 2
CantidadPorGenero=DataFrame1.value_counts("genero") #manera 1
#CantidadPorGenero=DataFrame1["genero"].value_counts() #manera 2
#print(CantidadPorGenero)
CantidadPorGenero.plot.bar(color="#5EB4D1")

plt.title("Cantidad por género")
plt.xlabel("GENEROS")
plt.ylabel("CANTIDAD")

#Guardar segunda gráfica
plt.savefig("generosCantidad.png", dpi=300,bbox_inches="tight")
plt.show()
plt.close()