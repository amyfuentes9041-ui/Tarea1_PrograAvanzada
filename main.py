from models import *
from datetime import datetime

def ejecutar_pruebas():
    # --- 1. PELÍCULAS ---
    print("REGISTRO DE INVENTARIO: PELÍCULAS")
    peliculas = [
        Pelicula("Matrix", "136", "B", "Ciencia Ficción"),
        Pelicula("Avengers: Endgame", "181", "A", "Acción"),
        Pelicula("Spider-Verse", "117", "A", "Animación"),
        Pelicula("Joker", "122", "B15", "Drama"),
        Pelicula("Cars", "117", "AA", "Animación"),
        Pelicula("Kung Fu Panda", "92", "AA", "Animación"),
        Pelicula("El Rey León", "118", "A", "Aventura"),
        Pelicula("It", "135", "C", "Terror"),
        Pelicula("Toy Story", "81", "AA", "Animación"),
        Pelicula("Interstellar", "169", "A", "Sci-Fi")
    ]
    for i, p in enumerate(peliculas):
        print(f"Pelicula {i+1}: {p.titulo} ({p.duracion} min)")

    # --- 2. USUARIOS ---
    print("\nREGISTRO DE INVENTARIO: USUARIOS")
    usuarios = [Usuario(i+1, n, f"{n.lower()}@mail.com", "555") for i, n in enumerate(["Juan", "Pedro", "Carlos", "Luis", "Maria", "Jose", "Ana", "Luz", "Juana", "Sofia"])]
    for i, u in enumerate(usuarios):
        print(f"Usuario {i+1}: {u.nombre} - Email: {u.email}")

    # --- 3. EMPLEADOS ---
    print("\nREGISTRO DE INVENTARIO: EMPLEADOS")
    empleados = [
        Empleado(101, "Roberto", "rob@cine.com", "01", "E01", RolEmpleado.ADMIN, "M"),
        Empleado(102, "Lucía", "luc@cine.com", "02", "E02", RolEmpleado.TAQUILLERO, "V"),
        Empleado(103, "Miguel", "mig@cine.com", "03", "E03", RolEmpleado.LIMPIEZA, "N"),
        Empleado(104, "Elena", "ele@cine.com", "04", "E04", RolEmpleado.TAQUILLERO, "M"),
        Empleado(105, "David", "dav@cine.com", "05", "E05", RolEmpleado.ADMIN, "V"),
        Empleado(106, "Sonia", "son@cine.com", "06", "E06", RolEmpleado.LIMPIEZA, "M"),
        Empleado(107, "Hugo", "hug@cine.com", "07", "E07", RolEmpleado.TAQUILLERO, "N"),
        Empleado(108, "Paola", "pao@cine.com", "08", "E08", RolEmpleado.TAQUILLERO, "V"),
        Empleado(109, "Iván", "iva@cine.com", "09", "E09", RolEmpleado.LIMPIEZA, "N"),
        Empleado(110, "Rosa", "ros@cine.com", "10", "E10", RolEmpleado.TAQUILLERO, "M")
    ]
    for e in empleados:
        print(f"ID: {e.id_empleado} | Nombre: {e.nombre} | Rol: {e.rol.value}")

    print("\n>>> PRUEBA DE MÉTODOS INDIVIDUALES")
    for i in range(5): usuarios[i].login()
    
    print(f"\nVerificando permisos de Admin para {empleados[0].nombre}:")
    empleados[0].gestionar_funciones()
    print(f"Verificando permisos de Limpieza para {empleados[2].nombre}:")
    empleados[2].gestionar_funciones()

    # --- 4. RETO DE RESERVA ---
    print("\n>>> INICIANDO PROCESO DE RESERVA...")
    sala_imax = Sala(501, "Sala 04 (IMAX)", "Plaza Diamante", TipoSala.IMAX, 100, True)
    funcion_avengers = Funcion(1, peliculas[1], sala_imax, datetime(2026, 1, 20, 20, 0), 150.0)

    # Bloqueamos el asiento A2 para que falle
    sala_imax.asientos_ocupados.add("A2")

    usuario_actual = usuarios[0]
    print(f"Usuario: {usuario_actual.nombre} | Puntos: {usuario_actual.puntos_fidelidad}")
    print(f"Película: {funcion_avengers.pelicula.titulo} | Sala: {sala_imax.nombre}")

    # INTENTO 1 (EL QUE FALLA)
    asientos_pedidos = ["A1", "A2", "B5"]
    print(f"Seleccione sus asientos: {asientos_pedidos}")
    print("[SISTEMA]: Verificando disponibilidad...")

    try:
        # Esto lanzará la excepción
        reserva = Reserva(995, usuario_actual, funcion_avengers, asientos_pedidos)
    except Exception as e:
        # AQUÍ ES DONDE SE "ATRAPA" EL ERROR PARA QUE NO SE CORTE EL PROGRAMA
        print(f"[ERROR]: {e}") 
        print("[SISTEMA]: Por favor, seleccione asientos disponibles.")

    # INTENTO 2 (EL CORRECTO)
    nuevos_asientos = ["A1", "A3", "B5"]
    print(f"\nSeleccione sus asientos: {nuevos_asientos}")
    reserva_ok = Reserva(995, usuario_actual, funcion_avengers, nuevos_asientos)
    print(f"[OK]: Asientos {nuevos_asientos} seleccionados con éxito.")
    
    # Aplicar promo y finalizar
    print("\n>>> APLICANDO GESTIÓN COMERCIAL...")
    promo = Promocion("PROMO_ESTUDIANTE", "Descuento", 20.0, datetime(2026, 12, 31))
    reserva_ok.aplicar_promocion(promo)
    reserva_ok.confirmar_pago()
    
    print("\n>>> TICKET FINAL")
    reserva_ok.generar_ticket()
    print("\n--- VALIDACIÓN DE DATOS FINALIZADA ---")

if __name__ == "__main__":
    ejecutar_pruebas()

