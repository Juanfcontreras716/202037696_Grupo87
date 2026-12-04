# ESCENARIO 5: Controlador de Carga Solar Fotovoltaica (Módulo Phocos MPPT)
# Script de Consulta Dinámica Segura

mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False
    }
}


def consultar_registros_mppt():
    print("==========================================================")
    print("       SISTEMA DE CONSULTA DE REGISTROS - MPPT PHOCOS     ")
    print("==========================================================")
    print("Direcciones de memoria disponibles: 0x10, 0x11, 0x15")

    # Control numérico en el ciclo para limitar iteraciones 
    # y proteger la terminal
    intentos_maximos = 3
    intentos_actuales = 0

    while intentos_actuales < intentos_maximos:
        entrada_usuario = input
    (
    "\nIngrese la dirección hexadecimal "
    "del registro a consultar: "
             ).strip()

        # Interacción dinámica utilizando el método seguro .get()
    resultado_registro = mppt_phocos.get(entrada_usuario)

    if resultado_registro is not None:
            print(
    f"\n[ÉXITO] Registro encontrado "
    f"en la dirección '{entrada_usuario}':"
)
            for sub_clave, valor in resultado_registro.items():
                print(f"  -> {sub_clave}: {valor}")
        break
               else:
            intentos_actuales += 1
            restantes = intentos_maximos - intentos_actuales
            print(
    f"[ERROR CONTROLADO] La dirección '{entrada_usuario}' "
    f"no existe en el mapa de memoria."
)
           if restantes > 0:
                print(f"Te quedan {restantes} intento(s).")
            else:
                print(
                    "\n[AVISO DE SEGURIDAD] Límite máximo de "
                    "intentos alcanzado. Finalizando ejecución."
                )
)

if __name__ == "__main__":
    consultar_registros_mppt()
