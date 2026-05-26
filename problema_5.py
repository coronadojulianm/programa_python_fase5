# FASE 5 - FUNDAMENTOS DE PROGRAMACIÓN
# Problema 4 - Videoteca Digital
# Estudiante: Julian Yesid Coronado Muñoz

# MATRIZ DE DATOS
# Formato:
# [Titulo, Año de lanzamiento, Calificación, Género]

videoteca = [
    ["Inception", 2010, 8.8, "Ciencia Ficcion"],
    ["Interstellar", 2014, 8.7, "Ciencia Ficcion"],
    ["The Batman", 2022, 8.1, "Accion"],
    ["Avatar 2", 2022, 7.9, "Aventura"],
    ["Joker", 2019, 8.5, "Drama"],
    ["Dune", 2021, 8.3, "Ciencia Ficcion"],
    ["Top Gun Maverick", 2022, 8.4, "Accion"]
]


# FUNCION PARA CONTAR TITULOS
def contar_titulos_populares(lista, calificacion_minima, anio_limite):

    contador = 0

    # Recorrer toda la matriz
    for titulo in lista:

        nombre = titulo[0]
        anio = titulo[1]
        calificacion = titulo[2]
        genero = titulo[3]

        # Verificar condiciones
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador


# PARAMETROS DE BUSQUEDA
umbral_calificacion = 8.0
anio_minimo = 2020


# LLAMADO DE LA FUNCION
resultado = contar_titulos_populares(
    videoteca,
    umbral_calificacion,
    anio_minimo
)


# SALIDA FINAL
print("==========================================")
print(" VIDEOTECA DIGITAL ")
print("==========================================")

print("Calificacion minima:", umbral_calificacion)
print("Año minimo:", anio_minimo)

print("------------------------------------------")

print("Cantidad de titulos populares y recientes:", resultado)

print("==========================================")