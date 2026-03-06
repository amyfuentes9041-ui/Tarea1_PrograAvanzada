from datetime import datetime
from enum import Enum

# --- ENUMS ---
class TipoSala(Enum):
    DOS_D = "2D"
    TRES_D = "3D"
    IMAX = "IMAX"

class RolEmpleado(Enum):
    TAQUILLERO = "TAQUILLERO"
    ADMIN = "ADMIN"
    LIMPIEZA = "LIMPIEZA"

class EstadoReserva(Enum):
    PENDIENTE = "PENDIENTE"
    PAGADA = "PAGADA"
    CANCELADA = "CANCELADA"

# --- MODULO DE PERSONAS ---
class Persona: # Clase Base Abstracta [cite: 18]
    def __init__(self, id_persona: int, nombre: str, email: str, telefono: str):
        self.id_persona = id_persona
        self.nombre = nombre
        self.email = email
        self.telefono = telefono

    def login(self):
        print(f"[AUTH]: {self.nombre} ha iniciado sesión.")

    def logout(self):
        print(f"[AUTH]: {self.nombre} ha cerrado sesión.")

    def actualizar_datos(self): # Requerido [cite: 20]
        print(f"[SISTEMA]: Datos de {self.nombre} actualizados.")

class Usuario(Persona):
    def __init__(self, id_persona, nombre, email, telefono):
        super().__init__(id_persona, nombre, email, telefono)
        self.puntos_fidelidad = 0
        self.historial_reservas = []

    def consultar_promociones(self):
        print(f"[PROMO]: Consultando promociones disponibles para {self.nombre}...")

class Empleado(Persona):
    def __init__(self, id_persona, nombre, email, telefono, id_empleado: str, rol: RolEmpleado, horario: str):
        super().__init__(id_persona, nombre, email, telefono)
        self.id_empleado = id_empleado
        self.rol = rol
        self.horario = horario

    def gestionar_funciones(self): # Solo Admin [cite: 26]
        if self.rol == RolEmpleado.ADMIN:
            print(f"[ADMIN]: {self.nombre} está gestionando la cartelera.")
            return True
        print(f"[ERROR]: Acceso denegado para el rol {self.rol.value}.")
        return False

# --- MODULO DE INFRAESTRUCTURA ---
class Espacio:
    def __init__(self, id_espacio: int, nombre: str, ubicacion: str):
        self.id_espacio = id_espacio
        self.nombre = nombre
        self.ubicacion = ubicacion

    def verificar_disponibilidad(self):
        return True

    def limpiar_espacio(self): # Requerido [cite: 30]
        print(f"[MANTENIMIENTO]: Limpiando el espacio: {self.nombre}.")

class Sala(Espacio):
    def __init__(self, id_espacio, nombre, ubicacion, tipo: TipoSala, capacidad: int, es_vip: bool):
        super().__init__(id_espacio, nombre, ubicacion)
        self.tipo = tipo
        self.capacidad_total = capacidad
        self.es_vip = es_vip
        self.asientos_ocupados = set()

    def ajustar_aforo(self, nueva_capacidad):
        self.capacidad_total = nueva_capacidad

class ZonaComida(Espacio):
    def __init__(self, id_espacio, nombre, ubicacion):
        super().__init__(id_espacio, nombre, ubicacion)
        self.inventario = {} # Map<String, int> [cite: 36]

    def actualizar_inventario(self, producto: str, cantidad: int):
        self.inventario[producto] = cantidad

    def vender_producto(self, producto: str): # Requerido [cite: 37]
        if producto in self.inventario and self.inventario[producto] > 0:
            self.inventario[producto] -= 1
            print(f"[VENTA]: {producto} vendido.")
        else:
            print(f"[ERROR]: {producto} sin stock.")

# --- LOGICA DE PELICULAS ---
class Pelicula:
    def __init__(self, titulo, duracion, clasificacion, genero):
        self.titulo = titulo
        self.duracion = duracion # minutos [cite: 40]
        self.clasificacion = clasificacion
        self.genero = genero

    def es_apta_para_todo_publico(self): # Requerido [cite: 41]
        return self.clasificacion in ["A", "AA"]

class Funcion:
    def __init__(self, id_funcion: int, pelicula: Pelicula, sala: Sala, horario: datetime, precio: float):
        self.id_funcion = id_funcion
        self.pelicula = pelicula
        self.sala = sala
        self.horario_inicio = horario
        self.precio_base = precio

# --- GESTION COMERCIAL ---
class Promocion:
    def __init__(self, codigo, descripcion, descuento: float, expiracion: datetime):
        self.codigo = codigo
        self.porcentaje_descuento = descuento
        self.fecha_expiracion = expiracion

    def es_valida(self):
        return datetime.now() <= self.fecha_expiracion

class Reserva:
    def __init__(self, id_reserva: int, usuario: Usuario, funcion: Funcion, asientos: list):
        # Validar disponibilidad de asientos (Reto 56) 
        for asiento in asientos:
            if asiento in funcion.sala.asientos_ocupados:
                raise Exception(f"El asiento {asiento} ya está ocupado.")
        
        self.id_reserva = id_reserva
        self.usuario = usuario
        self.funcion = funcion
        self.asientos = asientos
        self.monto_total = len(asientos) * funcion.precio_base
        self.estado = EstadoReserva.PENDIENTE

    def aplicar_promocion(self, promo: Promocion):
        if promo.es_valida():
            descuento = self.monto_total * (promo.porcentaje_descuento / 100)
            self.monto_total -= descuento
            print(f"[SISTEMA]: Descuento del {promo.porcentaje_descuento}% aplicado.")

    def confirmar_pago(self):
        for asiento in self.asientos:
            self.confirmar_asiento(asiento)
        self.estado = EstadoReserva.PAGADA

    def confirmar_asiento(self, asiento):
        self.funcion.sala.asientos_ocupados.add(asiento)

    def generar_ticket(self):
        print(f"\n--- TICKET #{self.id_reserva} ---")
        print(f"Usuario: {self.usuario.nombre}\nPelicula: {self.funcion.pelicula.titulo}")
        print(f"Asientos: {self.asientos}\nTotal: ${self.monto_total}")
        print("-" * 20)        