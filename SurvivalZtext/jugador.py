from collections import defaultdict
from efectos import write, writefast
from objetos import lista_objetos
from copy import deepcopy


def barra(valor, maximo=100, longitud=20):
    valor = max(0, min(valor, maximo))

    llenos = int((valor / maximo) * longitud)

    vacios = longitud - llenos

    return "█" * llenos + "░" * vacios

class Jugador:


    def __init__(self,nombre):

        self.nombre = nombre
        self.nivel = 1
        self.experiencia = 0
        self.experiencia_siguiente = 150
        self.municion = 6
        self.defendiendo = False
        self.vida_maxima = 100
        self.vida = self.vida_maxima
        self.hambre = 0
        self.sed = 0
        self.moral_maxima = 100
        self.moral = self.moral_maxima

        self.dia = 1
        self.hora = 8
        self.clima = "Soleado"
        self.localizacion="Refugio"
        self.inventario=[]
        self.almacen = []

        self.capacidad_base = 25
        self.mochila = None
        self.hoguera = None

        self.companeros=[]
        self.notas_recogidas = set()

    def comprobar_nivel(self):

        while self.experiencia >= self.experiencia_siguiente:
            self.experiencia -= self.experiencia_siguiente

            self.nivel += 1

            self.experiencia_siguiente = int(
                self.experiencia_siguiente * 1.5
            )

            self.vida_maxima += 10
            self.vida = self.vida_maxima

            self.moral_maxima += 5
            self.moral = self.moral_maxima

            write(
                f"\n🎉 Has subido al nivel {self.nivel}"
            )
            writefast(
                "❤️ Tu vida máxima ha aumentado +10"
            )
            writefast(
                "😊 Tu moral ha aumentado +5"
            )

    def encender_hoguera(self):

        self.hoguera = {
            "localizacion": self.localizacion,
            "tiempo_restante": 24
        }

        print(
            "\n🔥 Has encendido una hoguera."
        )

        print(
            "🔥 Durará 24 horas."
        )

    def tiene_hoguera(self):

        if self.hoguera is None:
            return False

        if self.hoguera["localizacion"] != self.localizacion:
            return False

        return self.hoguera["tiempo_restante"] > 0





    def avanzar_tiempo(self,horas):
        import random


        self.hora += horas

        # =========================
        # DURACIÓN DE LA HOGUERA
        # =========================

        if self.hoguera is not None:

            self.hoguera["tiempo_restante"] -= horas

            if self.hoguera["tiempo_restante"] <= 0:

                self.hoguera = None

                print(
                    "\n🔥 La hoguera se ha apagado."
                )


        while self.hora >= 24:

            self.hora -= 24

            self.dia += 1

            print(f"\n🌅 Comienza el día {self.dia}")

            self.consumir_diario()


        self.hambre += horas * 2

        self.sed += horas * 3


        self.control_supervivencia()
        self.limitar_estadisticas()

        if random.randint(1, 5) == 1:
            self.clima = random.choice(
                [
                    "Soleado",
                    "Lluvia",
                    "Tormenta",
                    "Niebla"
                ]
            )

    def control_supervivencia(self):

        self.hambre = min(self.hambre, 100)
        self.sed = min(self.sed, 100)

        if self.hambre >= 80:

            daño = (self.hambre - 79) // 5

            self.vida -= daño

            print(
                f"\n🍖 El hambre te debilita (-{daño} vida)."
            )

            if self.hambre >= 100:
                self.moral -= 8

                print(
                    "\n😞 Estás completamente hambriento."
                )

                print(
                    "🧠 Has perdido 8 de moral."
                )

            input("\nPulsa ENTER para continuar...")

        if self.sed >= 80:

            daño = (self.sed - 79) // 4

            self.vida -= daño

            print(
                f"\n💧 La sed te debilita (-{daño} vida)."
            )

            if self.sed >= 100:
                self.moral -= 10

                print(
                    "\n😞 Estás completamente deshidratado."
                )

                print(
                    "🧠 Has perdido 10 de moral."
                )

            input("\nPulsa ENTER para continuar...")

        if self.vida < 0:
            self.vida = 0

        self.limitar_estadisticas()

    def limitar_estadisticas(self):

        self.vida = max(0, min(self.vida_maxima, self.vida))
        self.moral = max(0, min(self.moral_maxima, self.moral))
        self.moral = max(0, min(self.moral_maxima, self.moral))
        self.hambre = max(0, min(100, self.hambre))
        self.sed = max(0, min(100, self.sed))



    def estado(self):

        print("\n==========================")

        print(self.nombre)

        print("==========================")

        print(
            f"❤️ Vida     [{barra(self.vida, self.vida_maxima)}] "
            f"{self.vida}/{self.vida_maxima}")
        print(f"🍖 Hambre   [{barra(self.hambre)}] {self.hambre}/100")
        print(f"💧 Sed      [{barra(self.sed)}] {self.sed}/100")
        print(
            f"😊 Moral    [{barra(self.moral, self.moral_maxima)}] "
            f"{self.moral}/{self.moral_maxima}")
        print(f"⭐ Nivel: {self.nivel}")
        print(f"✨ Experiencia: "f"{self.experiencia}/{self.experiencia_siguiente}")
        print("---")
        print(f"📅 Día {self.dia}")
        print(f"⏰ Hora {self.hora}:00")
        print(f"🌦️ Clima: {self.clima}")
        print(f" Munición: {self.municion}")

        print("🎒 Inventario:")

        print(
            f"⚖️ Peso: "
            f"{self.peso_total()} / "
            f"{self.capacidad_peso()} kg"
        )

        grupos = self.inventario_agrupado()

        if not grupos:

            print("- Vacío")

        else:

            for nombre, objetos in grupos.items():

                cantidad = sum(
                    objeto.cantidad
                    for objeto in objetos
                )

                primero = objetos[0]

                # =========================
                # OBJETOS CON DURABILIDAD
                # =========================

                if primero.tiene_durabilidad():

                    print(
                        f"- {nombre} "
                        f"| {primero.estado()} "
                        f"| Durabilidad: "
                        f"{primero.durabilidad}/100"
                    )

                # =========================
                # OBJETOS CON USOS
                # =========================

                elif primero.usos is not None:

                    usos_totales = sum(
                        objeto.usos_restantes
                        for objeto in objetos
                    )

                    print(
                        f"- {nombre} x{cantidad} : "
                        f"{usos_totales} usos"
                    )

                # =========================
                # OBJETOS NORMALES
                # =========================

                else:

                    print(
                        f"- {nombre} x{cantidad}"
                    )



    def consumir_diario(self):

        comida = None
        agua = None

        for objeto in self.inventario:

            if objeto.nombre == "Lata de comida" and comida is None:
                comida = objeto

            elif objeto.nombre == "Botella de agua" and agua is None:
                agua = objeto

        # ---------- COMIDA ----------

        if comida:

            comida.usar(self)

            print("\n🍖 Has comido una ración.")

            if comida.usos_restantes <= 0:
                self.inventario.remove(comida)

                print("La lata se ha terminado.")

        else:

            print("\n⚠️ No tienes comida.")
            self.vida -= 8
            self.moral -= 10

        # ---------- AGUA ----------

        if agua:

            agua.usar(self)

            print("💧 Has bebido agua.")

            if agua.usos_restantes <= 0:
                self.inventario.remove(agua)

                print("La botella está vacía.")

        else:

            print("⚠️ No tienes agua.")
            self.vida -= 12
            self.moral -= 15

        self.limitar_estadisticas()



    def datos_guardado(self):


        return {

            "nombre":self.nombre,

            "vida":self.vida,
            "vida_maxima":self.vida_maxima,

            "hambre":self.hambre,

            "sed":self.sed,

            "moral":self.moral,
            "moral_maxima": self.moral_maxima,

            "nivel": self.nivel,
            "experiencia": self.experiencia,
            "experiencia_siguiente": self.experiencia_siguiente,

            "dia":self.dia,

            "hora":self.hora,

            "clima":self.clima,

            "localizacion":self.localizacion,

            "hoguera": self.hoguera,

            "municion": self.municion,

            "inventario":
                [
                    objeto.datos()
                    for objeto in self.inventario
                ],

            "almacen":
                [
                    objeto.datos()
                    for objeto in self.almacen
                ],

            "companeros": self.companeros,

            "notas_recogidas": list(self.notas_recogidas),

        }

    def cargar_datos(self, datos):

        self.nombre = datos["nombre"]

        self.vida = datos["vida"]
        self.vida_maxima = datos.get("vida_maxima", 100)
        self.hambre = datos["hambre"]
        self.sed = datos["sed"]
        self.moral = datos["moral"]
        self.moral_maxima = datos.get("moral_maxima", 100)

        self.nivel = datos.get("nivel", 1)
        self.experiencia = datos.get("experiencia", 0)
        self.experiencia_siguiente = datos.get(
            "experiencia_siguiente",
            100
        )

        self.dia = datos["dia"]
        self.hora = datos["hora"]

        self.clima = datos.get(
            "clima",
            "Soleado"
        )

        self.localizacion = datos["localizacion"]

        self.hoguera = datos.get(
            "hoguera",
            False
        )

        self.municion = datos.get(
            "municion",
            0
        )

        # =====================================
        # INVENTARIO
        # =====================================

        self.inventario = []

        objetos_base = lista_objetos()

        for datos_objeto in datos.get("inventario", []):

            nombre_objeto = datos_objeto["nombre"]

            objeto_base = objetos_base.get(
                nombre_objeto
            )

            if objeto_base is None:
                continue

            objeto = deepcopy(objeto_base)

            # Datos generales
            objeto.peso = datos_objeto.get(
                "peso",
                objeto.peso
            )

            objeto.descripcion = datos_objeto.get(
                "descripcion",
                objeto.descripcion
            )

            objeto.daño = datos_objeto.get(
                "daño",
                0
            )

            objeto.durabilidad = datos_objeto.get(
                "durabilidad",
                objeto.durabilidad
            )

            objeto.desgaste = datos_objeto.get(
                "desgaste",
                0
            )

            objeto.atasco = datos_objeto.get(
                "atasco",
                0
            )

            objeto.apilable = datos_objeto.get(
                "apilable",
                True
            )

            objeto.cantidad = datos_objeto.get(
                "cantidad",
                1
            )

            objeto.usos = datos_objeto.get(
                "usos",
                objeto.usos
            )

            objeto.reparable = datos_objeto.get(
                "reparable",
                False
            )

            objeto.accion_principal = datos_objeto.get(
                "accion_principal",
                "Usar"
            )

            # =====================================
            # MUY IMPORTANTE:
            # CONSERVAR LOS USOS INDIVIDUALES
            # =====================================

            objeto.usos_restantes = datos_objeto.get(
                "usos_restantes",
                objeto.usos_restantes
            )

            self.inventario.append(objeto)

        # =====================================
        # ALMACÉN
        # =====================================

        self.almacen = []

        for datos_objeto in datos.get("almacen", []):

            nombre_objeto = datos_objeto["nombre"]

            objeto_base = objetos_base.get(
                nombre_objeto
            )

            if objeto_base is None:
                continue

            objeto = deepcopy(objeto_base)

            objeto.peso = datos_objeto.get(
                "peso",
                objeto.peso
            )

            objeto.descripcion = datos_objeto.get(
                "descripcion",
                objeto.descripcion
            )

            objeto.daño = datos_objeto.get(
                "daño",
                0
            )

            objeto.durabilidad = datos_objeto.get(
                "durabilidad",
                objeto.durabilidad
            )

            objeto.desgaste = datos_objeto.get(
                "desgaste",
                0
            )

            objeto.atasco = datos_objeto.get(
                "atasco",
                0
            )

            objeto.tipo_arma = datos_objeto.get(
                "tipo_arma",
                objeto.tipo_arma
            )

            objeto.tipo_arma = datos_objeto.get(
                "tipo_arma",
                objeto.tipo_arma
            )

            objeto.apilable = datos_objeto.get(
                "apilable",
                True
            )

            objeto.cantidad = datos_objeto.get(
                "cantidad",
                1
            )

            objeto.usos = datos_objeto.get(
                "usos",
                objeto.usos
            )

            objeto.reparable = datos_objeto.get(
                "reparable",
                False
            )

            objeto.accion_principal = datos_objeto.get(
                "accion_principal",
                "Usar"
            )

            # =====================================
            # CONSERVAR USOS DEL ALMACÉN
            # =====================================

            objeto.usos_restantes = datos_objeto.get(
                "usos_restantes",
                objeto.usos_restantes
            )

            self.almacen.append(objeto)

        # =====================================
        # COMPAÑEROS
        # =====================================

        self.companeros = datos.get(
            "companeros",
            []
        )
        self.notas_recogidas = set(
            datos.get("notas_recogidas", [])
        )

    def arma_de_fuego(self):

        for objeto in self.inventario:

            if objeto.es_arma_de_fuego():
                return objeto

        return None

    def arma_cuerpo_a_cuerpo(self):

        for objeto in self.inventario:

            if objeto.es_arma_cuerpo_a_cuerpo():
                return objeto

        return None

    def peso_total(self):

        return sum(
            objeto.peso * objeto.cantidad
            for objeto in self.inventario
        )

    def peso_almacen(self):

        return sum(
            objeto.peso * objeto.cantidad
            for objeto in self.almacen
        )

    def capacidad_peso(self):

        capacidad = self.capacidad_base

        if self.mochila is not None:
            capacidad += self.mochila.capacidad

        return capacidad

    def puede_viajar(self):
        return self.peso_total() <= self.capacidad_peso()



    def inventario_agrupado(self):

        grupos = defaultdict(list)

        for objeto in self.inventario:
            grupos[objeto.nombre].append(objeto)

        return grupos


    def inventario_agrupado_almacen(self):

        grupos = defaultdict(list)

        for objeto in self.almacen:
            grupos[objeto.nombre].append(objeto)

        # Unificar cantidades del mismo objeto
        for nombre, objetos in grupos.items():

            if len(objetos) > 1:

                principal = objetos[0]

                for objeto in objetos[1:]:

                    principal.cantidad += objeto.cantidad

                    if principal.usos_restantes is not None:
                        principal.usos_restantes += (
                            objeto.usos_restantes
                        )

                grupos[nombre] = [principal]

        return grupos


