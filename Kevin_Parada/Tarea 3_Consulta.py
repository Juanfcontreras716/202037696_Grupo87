# Mapa de registros - Sensor BME680
mapa_bme680 = {
    "0x60": {
        "nombre_registro": "Configuracion de Filtro",
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "nombre_registro": "Control de Gas",
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "nombre_registro": "Datos de Humedad",
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

# Contador para controlar el numero de busquedas
contador_busquedas = 0
max_busquedas = 5  # Limite de consultas

print("Consulta de Registros - Sensor BME680 ")
print(f"Limite de consultas activo: {max_busquedas}\n")

while contador_busquedas < max_busquedas:
    entrada = input(
        "Ingrese direccion hexadecimal (ej: 0x60) o escriba 'salir': ")
    # Salida controlada
    if entrada.lower() == "salir":
        print("Sesion finalizada por el usuario.")
        break
    # Busqueda con el metodo .get()
    registro = mapa_bme680.get(entrada)
    if registro is not None:
        print(f"\nRegistro encontrado: {registro['nombre_registro']}")
        print(f"  Direccion         : {entrada}")
        print(f"  Estado (status)   : {registro['status']}")
        print(f"  Valor Calibracion : {registro['calib_val']}")
        print(f"  Limite Operativo  : {registro['limit']}")
        print("-" * 45 + "\n")
    else:
        print(
            f"\nADVERTENCIA: La direccion '{entrada}' NO existe en el mapa de memoria.")
    f"\nADVERTENCIA: La direccion '{entrada}' "
    f"NO existe en el mapa de memoria."
)
        print("Direcciones validas: 0x60, 0x61, 0x62\n")
    contador_busquedas += 1

if contador_busquedas >= max_busquedas:
    print(
    "Limite de consultas alcanzado. "
    "Programa finalizado para proteger memoria."
)
