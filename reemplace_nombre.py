# -*- coding: utf-8 -*-
import os

# Carpeta donde estan los HTML
carpeta_html = r"D:\Stephany Chiroque\MEF_2026\CARGA_OBSERVATORIO_INMOBILIARIO\html_ofertas"

for archivo in os.listdir(carpeta_html):

    # Validar que sea html
    if archivo.lower().endswith(".html"):

        ruta_actual = os.path.join(carpeta_html, archivo)

        # Quitar extension
        nombre_sin_ext = os.path.splitext(archivo)[0]

        # Validar texto
        if "_Urbania_" in nombre_sin_ext:

            # Obtener ultimo valor
            nuevo_nombre = nombre_sin_ext.split("_Urbania_")[-1]

            # Agregar extension
            nuevo_nombre_html = nuevo_nombre + ".html"

            ruta_nueva = os.path.join(carpeta_html, nuevo_nombre_html)

            # Verificar si ya existe
            if os.path.exists(ruta_nueva):

                print("YA EXISTE:")
                print(nuevo_nombre_html)
                print("-------------------")

            else:

                os.rename(ruta_actual, ruta_nueva)

                print("RENOMBRADO:")
                print("Antes :", archivo)
                print("Despues :", nuevo_nombre_html)
                print("-------------------")