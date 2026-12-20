# =====================================================================
# TAREA 4: COMPONENTE PRACTICO - SISTEMA DE GESTION DE VENTAS
# Curso: Fundamentos de algoritmia y programación (UNAD)
# =====================================================================

# --- 1. DEFINICION DE FUNCION MOSTRAR MENU
def mostrar_menu():
    """Función para desplegar la interfaz del menú interactivo en consola."""
    print("\n" + "=" * 55)
    print("       SISTEMA DE GESTIÓN DE VENTAS - MENÚ INTERACTIVO")
    print("=" * 55)
    print("1. Registrar o actualizar nombre de la sucursal")
    print("2. Registrar ventas diarias (7 días)")
    print("3. Consultar el total de ventas")
    print("4. Calcular y consultar el promedio de ventas")
    print("5. Verificar cumplimiento de la meta semanal")
    print("6. Mostrar reporte general básico")
    print("7. Salir del sistema")
    print("=" * 55)

# --- 2. DEFINICION DE FUNCION PRINCIPAL
def main():
    # -- 2.1 Definición de constantes del negocio --
    META_SEMANAL = 5000000.0
    UMBRAL_DIARIO = 700000.0
    TOTAL_DIAS = 7
    
    # -- 2.2 Variables de control y almacenamiento --
    nombre_sucursal = "Sucursal No Registrada"
    ventas_registradas = False
    suma_ventas = 0.0
    dias_superiores = 0
    
    # -- 2.3 Variable de control para mantener activo el ciclo while del menú y definición del ciclo --
    en_ejecucion = True

    while en_ejecucion:
        mostrar_menu()
        
        # - Validación robusta para la opción del menú (evita errores si ingresan letras) -
        try:
            opcion = int(input("Seleccione una opción (1 - 7): "))
        except ValueError:
            print("\n❌ Error de entrada: Por favor ingrese un número entero válido entre 1 y 7.")
            continue  # Retorna al inicio del ciclo while

        # - Estructura de decisión múltiple para el menú -
        if opcion == 1:
            print("\n--- REGISTRO DE SUCURSAL ---")
            nombre_ingresado = input("Ingrese el nombre de la sucursal: ").strip()
            if nombre_ingresado != "":
                nombre_sucursal = nombre_ingresado
                print(f"✅ ¡Sucursal registrada con éxito: {nombre_sucursal}!")
            else:
                print("⚠️ El nombre no puede estar vacío.")

        elif opcion == 2:
            print(f"\n--- REGISTRO DE VENTAS DIARIAS ({nombre_sucursal.upper()}) ---")
            suma_ventas = 0.0
            dias_superiores = 0
            
            # - Ciclo for para registrar los 7 días de la semana -
            for dia in range(1, TOTAL_DIAS + 1):
                while True:
                    try:
                        venta_dia = float(input(f"Ingrese el valor de las ventas del día {dia}: $"))
                        if venta_dia < 0:
                            print("⚠️ El valor de la venta no puede ser negativo. Intente de nuevo.")
                            continue
                        break
                    except ValueError:
                        print("❌ Error: Ingrese un valor numérico válido para la venta.")
                
                # Proceso: Acumulador y contador
                suma_ventas += venta_dia
                if venta_dia > UMBRAL_DIARIO:
                    dias_superiores += 1
            
            ventas_registradas = True
            print("✅ ¡Ventas de la semana registradas y procesadas correctamente!")

        elif opcion == 3:
            if not ventas_registradas:
                print("\n⚠️ Advertencia: Debe registrar las ventas de los 7 días primero (Opción 2).")
            else:
                print(f"\n--- CONSULTA DE TOTAL DE VENTAS ---")
                print(f"Sucursal: {nombre_sucursal}")
                print(f"Total acumulado: ${suma_ventas:,.2f}")

        elif opcion == 4:
            if not ventas_registradas:
                print("\n⚠️ Advertencia: Debe registrar las ventas de los 7 días primero (Opción 2).")
            else:
                promedio_ventas = suma_ventas / TOTAL_DIAS
                print(f"\n--- CÁLCULO DE PROMEDIO ---")
                print(f"Sucursal: {nombre_sucursal}")
                print(f"Promedio de ventas diarias: ${promedio_ventas:,.2f}")

        elif opcion == 5:
            if not ventas_registradas:
                print("\n⚠️ Advertencia: Debe registrar las ventas de los 7 días primero (Opción 2).")
            else:
                print(f"\n--- VERIFICACIÓN DE META SEMANAL ---")
                print(f"Meta establecida: ${META_SEMANAL:,.2f}")
                print(f"Total alcanzado: ${suma_ventas:,.2f}")
                if suma_ventas >= META_SEMANAL:
                    print("🎉 ¡Excelente! La meta semanal fue alcanzada con éxito.")
                else:
                    print("⚠️ La meta semanal no fue alcanzada en este periodo.")

        elif opcion == 6:
            if not ventas_registradas:
                print("\n⚠️ Advertencia: Debe registrar las ventas de los 7 días primero (Opción 2).")
            else:
                promedio_ventas = suma_ventas / TOTAL_DIAS
                estado_meta = "Alcanzada 🎉" if suma_ventas >= META_SEMANAL else "No alcanzada ⚠️"
                print("\n" + "=" * 55)
                print(f"          REPORTE GENERAL - {nombre_sucursal.upper()}")
                print("=" * 55)
                print(f"• Total de ventas semanales : ${suma_ventas:,.2f}")
                print(f"• Promedio de ventas diarias: ${promedio_ventas:,.2f}")
                print(f"• Días superiores al umbral (${UMBRAL_DIARIO:,.2f}): {dias_superiores} de {TOTAL_DIAS}")
                print(f"• Estado de la meta (${META_SEMANAL:,.2f}): {estado_meta}")
                print("=" * 55)

        elif opcion == 7:
            print(f"\n👋 Gracias por utilizar el sistema, {nombre_sucursal}. Saliendo del programa...")
            en_ejecucion = False  # Rompe el ciclo while y finaliza la ejecución

        else:
            print("\n❌ Opción no válida. Por favor, elija un número entre 1 y 7 en el menú.")


# --- * Punto de entrada principal del programa ---
if __name__ == "__main__":
    main()