from cine import *
from datetime import datetime, timedelta

# 1. INSTANCIACIÓN DE 10 OBJETOS (EVIDENCIA)
print("REGISTRO MANUAL DE DATOS (10 OBJETOS POR CLASE)")

# 10 Películas
peliculas = [Pelicula(f"Pelicula {i}", 120, "B", "Genero X") for i in range(1, 11)]
for p in peliculas: print(f"Instanciada: {p.titulo}")

# 10 Usuarios
usuarios = [Usuario(i, f"Cliente {i}", f"mail{i}@cine.com", "1234") for i in range(1, 11)]

# 10 Empleados
empleados = [Empleado(i, f"Emp {i}", "mail@cine.com", "00", f"E{i}", RolEmpleado.TAQUILLERO, "9-5") for i in range(1, 11)]

# 10 Salas
salas = [Sala(i, f"Sala {i}", "Plaza Norte", TipoSala.DOS_D, 50, False) for i in range(1, 11)]

print("\n--- PRUEBAS DE MÉTODOS INDIVIDUALES ---")
# Prueba limpiarEspacio [cite: 62]
salas[0].limpiar_espacio()
# Prueba login
usuarios[0].login()
# Prueba vender producto
dulceria = ZonaComida(99, "Dulces Central", "Pasillo 1")
dulceria.actualizar_inventario("Palomitas", 10)
dulceria.vender_producto("Palomitas")

print("\n>>> PRUEBA DE RETOS (FLUJO COMPLETO) <<<")
# Configuración del Reto
sala_reto = salas[3] # Sala 4
sala_reto.tipo = TipoSala.IMAX
funcion_dune = Funcion(500, peliculas[0], sala_reto, datetime.now(), 150.0)

print(f"Usuario: {usuarios[0].nombre}")
print(f"Pelicula: Dune Part Two | Sala: {sala_reto.nombre} (IMAX)")

# Simular asiento ocupado
sala_reto.asientos_ocupados.add("A2")
print("Seleccione sus asientos: A1, A2, B5")
print("[SISTEMA]: Verificando disponibilidad...")

try:
    reserva_fallida = Reserva(1, usuarios[0], funcion_dune, ["A1", "A2", "B5"])
except Exception as e:
    print(f"[ERROR]: {e}") # Aquí se cumple el reto de no asignar ocupados 

print("Seleccione sus asientos: A1, A3, B5")
reserva_ok = Reserva(995, usuarios[0], funcion_dune, ["A1", "A3", "B5"])
print(f"[OK]: Asientos {reserva_ok.asientos} bloqueados con éxito.")

# Aplicar promoción
promo = Promocion("PROMO_ESTUDIANTE", "Descuento", 20.0, datetime.now() + timedelta(days=1))
reserva_ok.aplicar_promocion(promo)
reserva_ok.confirmar_pago()
reserva_ok.generar_ticket()

print("\n--- VALIDACIÓN DE DATOS FINALIZADA ---")