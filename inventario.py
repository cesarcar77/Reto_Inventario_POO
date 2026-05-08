class EquipoTecnico:
    def __init__(self, serial, tipo, marca):
        self.serial = serial
        self.tipo = tipo
        self.marca = marca
        # Atributos encapsulados (privados con __)
        self.__estado = "Operativo"
        self.__historial_mantenimiento = []

    # Getter para consultar el estado (Encapsulación)
    def consultar_estado(self):
        return self.__estado

    # Método para registrar un mantenimiento (Modifica atributos privados)
    def registrar_mantenimiento(self, diagnostico, tecnico="Kimberly"):
        registro = {
            "fecha": "2026-05-08", 
            "diagnostico": diagnostico, 
            "tecnico": tecnico
        }
        self.__historial_mantenimiento.append(registro)
        self.__estado = "En Mantenimiento"
        print(f"🔧 Registro de mantenimiento guardado para el serial: {self.serial}")

    def finalizar_reparacion(self):
        self.__estado = "Operativo"
        print(f"✅ Reparación finalizada. El equipo {self.serial} está operativo.")

    def ver_historial(self):
        print(f"\n--- Historial Técnico del Equipo {self.serial} ---")
        if not self.__historial_mantenimiento:
            print("No hay registros previos.")
        for entrada in self.__historial_mantenimiento:
            print(f"-> {entrada['fecha']}: {entrada['diagnostico']} (Técnico: {entrada['tecnico']})")

# --- PRUEBA EN CONSOLA ---
# Simulando un equipo de una de las clínicas
mi_laptop = EquipoTecnico("HP-MED-001", "Laptop", "HP")

print(f"Estado Inicial: {mi_laptop.consultar_estado()}")

# Registramos una falla detectada
mi_laptop.registrar_mantenimiento("Cambio de disco duro por falla de lectura")

print(f"Estado tras reporte: {mi_laptop.consultar_estado()}")

# Finalizamos el proceso
mi_laptop.finalizar_reparacion()
mi_laptop.ver_historial()