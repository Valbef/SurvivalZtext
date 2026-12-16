
from objeto import Objeto
from efectos import write, writefast, writeslow

RESET = "\033[0m"
BOLD = "\033[1m"  #(Negrita)
LIGHT_GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RED = "\033[91m"
WHITE = "\033[97m"

# ===========================
# EFECTOS DE LOS OBJETOS
# ===========================

def comer_lata(jugador):

    jugador.hambre -= 25
    jugador.vida += 10
    jugador.moral += 3

def comer_pan(jugador):

    jugador.hambre -= 10
    jugador.vida += 5
    jugador.moral += 1

def comer_bocadillo_jamon(jugador):

    jugador.hambre -= 300
    jugador.vida += 25
    jugador.moral += 30

def comer_caramelos(jugador):

    jugador.hambre -= 5
    jugador.vida += 1
    jugador.moral += 5

def comer_jamon(jugador):

    jugador.hambre -= 10
    jugador.vida += 5
    jugador.moral += 15


def beber_agua(jugador):

    jugador.sed -= 35
    jugador.vida += 3
    jugador.moral += 2


def beber_cerveza(jugador):

    jugador.sed -= 20
    jugador.vida -= 1
    jugador.hambre -= 1
    jugador.moral += 1


def comer_carne_cruda(jugador):

    jugador.hambre -= 10
    jugador.vida += 5
    jugador.moral -= 5

    write("Lo importante es sobrevivir...")

def comer_carne_jabali_cruda(jugador):

    jugador.hambre -= 5
    jugador.vida += 2
    jugador.moral -= 5

    write("Esto sabe mejor cocinado...")

def comer_carne_infectada_cruda(jugador):

    jugador.hambre -= 5
    jugador.vida -= 15
    jugador.moral -= 15

    write("¿En serio te has comido esto?..")
    writeslow("...")
    writeslow("...")
    write("Te encuentras mal, tu salud y tu moral bajan...")


def comer_carne_cocinada(jugador):
    jugador.hambre -= 35
    jugador.vida += 15
    jugador.moral -= 2

    write("Parece que sabe mejor cocinada...")

def comer_carne_jabali_cocinada(jugador):
    jugador.hambre -= 40
    jugador.vida += 25
    jugador.moral += 15

    write("Posiblemente la mejor carne que puedo comer...")

def comer_carne_infectada_cocinada(jugador):
    jugador.hambre -= 15
    jugador.vida += 2
    jugador.moral -= 10

    write("¿En que estabas pensando?")
    writeslow("...")
    write("Esto sabe realmente mal...")
    writeslow("...")
    write("Por lo menos no te duele el estomago.")


def curar(jugador):

    jugador.vida += 40

    write(f"{LIGHT_GREEN}Has recuperado 40 de vida{RESET}")


def fumar_cigarrillos(jugador):

    # =====================================
    # BUSCAR CAJA DE CERILLAS
    # =====================================

    caja_cerillas = None

    for objeto in jugador.inventario:

        if (
            objeto.nombre == "Caja de cerillas"
            and objeto.usos_restantes > 0
        ):
            caja_cerillas = objeto
            break

    # =====================================
    # COMPROBAR CERILLAS
    # =====================================

    if caja_cerillas is None:

        writefast(
            "\n❌ No tienes cerillas para encender el cigarrillo."
        )

        input(
            "\nPulsa ENTER para continuar..."
        )

        return False

    # =====================================
    # CONSUMIR 1 CERILLA
    # =====================================

    caja_cerillas.usos_restantes -= 1

    caja_cerillas.cantidad = (
        caja_cerillas.usos_restantes
        + caja_cerillas.usos
        - 1
    ) // caja_cerillas.usos

    if caja_cerillas.usos_restantes <= 0:

        jugador.inventario.remove(
            caja_cerillas
        )

        write(
            "\n🔥 Has usado la última cerilla."
        )

    # =====================================
    # EFECTO DEL CIGARRILLO
    # =====================================

    jugador.sed += 2
    jugador.hambre +=1
    jugador.vida += 1
    jugador.moral += 4


    writefast(
        "\n🚬 Has fumado un cigarrillo."
    )

    return True


def abrir_caja_municion(jugador, objeto):

    if objeto.usos_restantes <= 0:

        print("\n❌ La caja está vacía.")

        return False


    jugador.municion += 6

    objeto.usos_restantes -= 1


    print("\n📦 Has abierto una caja de munición.")
    print("🔫 Has conseguido 6 balas.")


    if objeto.usos_restantes <= 0:

        print("📦 La caja de munición se ha agotado.")

        jugador.inventario.remove(objeto)

        return True


    return False

def reparar_objeto(jugador, objeto):

    import random

    kit = None
    herramientas = None

    # =========================
    # BUSCAR RECURSOS
    # =========================

    for obj in jugador.inventario:

        # El KIT tiene prioridad
        if (
            obj.nombre == "Kit de reparación"
            and obj.usos_restantes is not None
            and obj.usos_restantes > 0
        ):
            kit = obj

        # Herramientas como segunda opción
        elif (
            obj.nombre == "Herramientas"
            and obj.usos_restantes is not None
            and obj.usos_restantes > 0
        ):
            herramientas = obj

    # =========================
    # COMPROBAR OBJETO
    # =========================

    #if objeto.durabilidad is None:

        #print("\n❌ Este objeto no se puede reparar.")

        #return False

    if objeto.durabilidad >= 100:

        print("\n🔧 El objeto ya está en perfecto estado.")

        return False

    # =========================
    # COMPROBAR RECURSOS
    # =========================

    if kit is None and herramientas is None:

        writefast(
            "\n❌ No tienes Kits de reparación "
            "ni Herramientas."
        )

        return False

    # =========================
    # REPARAR CON KIT
    # =========================

    if kit is not None:

        reparacion = random.randint(5, 15)

        objeto.durabilidad += reparacion

        if objeto.durabilidad > 100:
            objeto.durabilidad = 100

        # Consumir 1 Kit
        kit.usos_restantes -= 1
        kit.cantidad -= 1

        print(
            f"\n🧰 Has usado un Kit de reparación."
        )

        writefast(
            f"🔧 Has reparado {objeto.nombre} "
            f"+{reparacion} durabilidad."
        )

        # =========================
        # KIT AGOTADO
        # =========================

        if (
            kit.usos_restantes <= 0
            or kit.cantidad <= 0
        ):

            jugador.inventario.remove(kit)

            print(
                "\n🧰 Te has quedado sin Kits de reparación."
            )

        else:

            print(
                f"🧰 Kits restantes: {kit.cantidad}"
            )

        return True

    # =========================
    # REPARAR CON HERRAMIENTAS
    # =========================

    reparacion = random.randint(10, 30)

    objeto.durabilidad += reparacion

    if objeto.durabilidad > 100:
        objeto.durabilidad = 100

    # Consumir 1 uso
    herramientas.usos_restantes -= 1

    herramientas.cantidad = (
        herramientas.usos_restantes
        + herramientas.usos
        - 1
    ) // herramientas.usos

    writefast(
        f"\n🔧 Has reparado {objeto.nombre} "
        f"+{reparacion} durabilidad."
    )

    print(
        f"🔧 Herramientas: "
        f"{herramientas.usos_restantes} usos restantes."
    )

    # =========================
    # HERRAMIENTAS AGOTADAS
    # =========================

    if herramientas.usos_restantes <= 0:

        jugador.inventario.remove(herramientas)

        writefast(
            "\n🔧 Tus Herramientas se han agotado."
        )

    return True



def escuchar_radio(jugador):

    pilas = None

    for objeto in jugador.inventario:

        if objeto.nombre == "Pilas":
            pilas = objeto
            break

    if pilas is None or pilas.usos_restantes <= 0:

        writefast("\n🔋 La radio no tiene pilas.")

        return False

    # Consumir una pila
    pilas.usos_restantes -= 1

    jugador.moral += 20

    if jugador.moral > 100:
        jugador.moral = 100

    write("\n📻 Escuchas la radio.")

    writefast("🔋 Has gastado 1 pila.")

    if pilas.usos_restantes <= 0:

        print("\n🔋 Te has quedado sin pilas.")

        jugador.inventario.remove(pilas)

    return True

def crear_lector_nota(titulo, contenido):

    def leer_nota(jugador):

        print("\n" + "=" * 45)
        write(f"📜 {titulo}")
        print("=" * 45)

        writefast(contenido)

        print("\n" + "=" * 45)

        input("\nPulsa ENTER para continuar...")

    return leer_nota


def consultar_mapa(jugador):

    posicion = jugador.localizacion

    mapa = f"""

=======================================================
                       🗺️ MAPA
=======================================================

🏠 Refugio
   │
   ▼
🌲 Bosque
   ├── 🏚️ Cabaña
   │
   ├── ⛽ Gasolinera ──────────────────────────────
   │     │                                        │
   │     └── 🔧 Taller Mecanico                   │
   │             │                                │
   │             └── 💥 Desguace                  │
   │                                              │
   └── 🏕️ Camping                                 │
         │                                        │
         └── 🏔️ Montaña                           │
               ├── 🗼 Torre Radio                 │
               │                                  │
               └── 🕳️ Cueva Montaña               │
                                                  │
                                                  │
⛽ Gasolinera ─────────────────────────────────────
   │
   ▼
🏙️ Centro Ciudad
   
   │     ├── 🍺 Bar 
   ├── 🏬 Centro Comercial
   │     └── 🏪 Supermercado
   │     
   ├── 🚔 Comisaría
   │     │
   │     └── 🏥 Hospital
   │           │
   │           └── 🧪 Laboratorio
   │
   ├── 🏫 Escuela
   │     └── 🚒 Estación Bomberos
   └── ⛪ Iglesia


=======================================================
          📍 Tu posición: {posicion}
=======================================================

"""

    print(mapa)

    input("\nPulsa ENTER para cerrar el mapa...")


# ===========================
# LISTA DE OBJETOS
# ===========================

def lista_objetos():

    return {

        # -------------------------
        # COMIDA (consumibles)
        # -------------------------

        "Lata de comida":

            Objeto(
                "Lata de comida",
                "comida",
                1,
                "Una lata que todavía parece segura.",
                efecto=comer_lata,
                apilable=True,
                cantidad=1,
                usos=2
            ),

        "Pan":

            Objeto(
                "Pan",
                "comida",
                0.7,
                "Una barra de pan.",
                efecto=comer_pan,
                apilable=True,
                cantidad=1,
                usos=4
            ),

        "Caramelos":

            Objeto(
                "Caramelos",
                "comida",
                0.15,
                "Caramelos comunes.",
                efecto=comer_caramelos,
                apilable=True,
                cantidad=1,
                usos=2
            ),

        "Bocadillo de Jamón":

            Objeto(
                "Bocadillo de Jamón",
                "comida",
                0.8,
                "Un gran bocadillo de jamón.",
                efecto=comer_bocadillo_jamon,
                apilable=True,
                cantidad=1,
                usos=4
            ),

        "Jamón Ibérico":

            Objeto(
                "Jamón Ibérico",
                "comida",
                0.5,
                "Un trozo de jamón bien conservado.",
                efecto=comer_jamon,
                apilable=True,
                cantidad=1,
                usos=2
            ),

        "Botella de agua":

            Objeto(
                "Botella de agua",
                "agua",
                1.5,
                "Agua potable.",
                efecto=beber_agua,
                apilable=True,
                cantidad=1,
                usos=3

            ),

        "Cerveza":

            Objeto(
                "Cerveza",
                "bebida",
                0.5,
                "Una lata de cerveza...",
                efecto=beber_cerveza,
                apilable=True,
                cantidad=1,
                usos=1

            ),

        "Carne infectada cruda":

            Objeto(
                "Carne infectada cruda",
                "comida",
                1,
                "Carne infectada cruda, esto huele horrible...",
                efecto=comer_carne_infectada_cruda,
                apilable=True,
                cantidad=1,
                usos=1
            ),

        "Carne cruda":

            Objeto(
                "Carne cruda",
                "comida",
                1,
                "Carne cruda, mejor no saber mas...",
                efecto=comer_carne_cruda,
                apilable=True,
                cantidad=1,
                usos=1
            ),

        "Carne de jabalí cruda":

            Objeto(
                "Carne de jabalí cruda",
                "comida",
                0.7,
                "Carne cruda de jabalí, deberias de cocinarla o algo...",
                efecto=comer_carne_jabali_cruda,
                apilable=True,
                cantidad=1,
                usos=1
            ),

        "Carne de jabalí cocinada":

            Objeto(
                "Carne de jabalí cocinada",
                "comida",
                0.5,
                "Carne cocinada de jabalí.",
                efecto=comer_carne_jabali_cocinada,
                apilable=True,
                cantidad=1,
                usos=2
            ),

        "Carne infectada cocinada":

            Objeto(
                "Carne infectada cocinada",
                "comida",
                1,
                "Carne infectada cocinada, no tiene buena pinta...",
                efecto=comer_carne_infectada_cocinada,
                apilable=True,
                cantidad=1,
                usos=2
            ),

        "Carne cocinada":

            Objeto(
                "Carne cocinada",
                "comida",
                1,
                "Carne cocinada, no estarías comiendo carne cruda, verdad?...",
                efecto=comer_carne_cocinada,
                apilable=True,
                cantidad=1,
                usos=2
            ),

        "Botiquín":

            Objeto(
                nombre="Botiquín",
                tipo="medicina",
                peso=1.5,
                descripcion="Material médico básico.",
                efecto=curar,
                apilable=True,
                cantidad=1,
                usos=1,
                accion_principal="Usar"
            ),

        "Caja de cigarrillos":

            Objeto(
                "Caja de cigarrillos",
                "tabaco",
                0.3,
                "Una caja de cigarillos.",
                efecto=fumar_cigarrillos,
                apilable=True,
                cantidad=1,
                usos=20
            ),

        # -------------------------
        # ARMAS
        # -------------------------

        "Cuchillo":

            Objeto(
                nombre="Cuchillo",
                tipo="arma",
                tipo_arma="cuerpo",
                peso=1,
                descripcion="Un cuchillo de supervivencia.",
                daño=20,
                reparable=True,
                apilable=False,
                durabilidad=70,
                desgaste=15,
                accion_principal="Equipar"
            ),

        "Lanza":

            Objeto(
                nombre="Lanza",
                tipo="arma",
                tipo_arma="cuerpo",
                peso=2.5,
                descripcion="Una lanza improvisada fabricada con madera y metal.",
                daño=25,
                durabilidad=80,
                desgaste=25,
                reparable=True,
                apilable=False,
                cantidad=1,
                accion_principal="Equipar"
            ),

        "Lanza buena":

            Objeto(
                nombre="Lanza buena",
                tipo="arma",
                tipo_arma="cuerpo",
                peso=3,
                descripcion="Una lanza resistente fabricada con madera y metal.",
                daño=30,
                durabilidad=100,
                desgaste=20,
                reparable=True,
                apilable=False,
                cantidad=1,
                accion_principal="Equipar"
            ),

        "Pistola":

            Objeto(
                nombre="Pistola",
                tipo="arma",
                tipo_arma="fuego",
                peso=2,
                descripcion="Una pistola de 9 mm.",
                daño=35,
                reparable=True,
                apilable=False,
                durabilidad=100,
                desgaste=20,
                atasco=12,
                accion_principal="Equipar"
            ),

        "Pistola casera":

            Objeto(
                nombre="Pistola casera",
                tipo="arma",
                tipo_arma="fuego",
                peso=2,
                descripcion="Una pistola casera de 9 mm.",
                daño=30,
                reparable=True,
                apilable=False,
                durabilidad=75,
                desgaste=25,
                atasco=20,
                accion_principal="Equipar"
            ),

        "Rifle casero":

            Objeto(
                nombre="Rifle casero",
                tipo="arma",
                tipo_arma="fuego",
                peso=3,
                descripcion="Un rifle casero de 9 mm.",
                daño=45,
                reparable=True,
                apilable=False,
                durabilidad=80,
                desgaste=25,
                atasco=15,
                accion_principal="Equipar"
            ),
        "Rifle de caza":

            Objeto(
                nombre="Rifle de caza",
                tipo="arma",
                tipo_arma="fuego",
                peso=3.5,
                descripcion="Un rifle de caza bien construido.",
                daño=52,
                reparable=True,
                apilable=False,
                durabilidad=90,
                desgaste=20,
                atasco=10,
                accion_principal="Equipar"
            ),



        # -------------------------
        # MUNICIÓN
        # -------------------------

        "Caja de munición":

            Objeto(
                nombre="Caja de munición",
                tipo="municion",
                peso=0.5,
                descripcion="Una caja con 6 balas.",
                cantidad=1,
                usos=1,
                accion_principal="Abrir"
            ),

        # -------------------------
        # UTILIDAD
        # -------------------------

        "Herramientas":

            Objeto(
                nombre="Herramientas",
                tipo="utilidad",
                peso=3,
                descripcion="Una caja de herramientas para reparar cosas.",
                apilable=True,
                cantidad=1,
                usos=4,
                accion_principal="Reparar"
            ),

        "Kit de reparación":

            Objeto(
                nombre="Kit de reparación",
                tipo="utilidad",
                peso=1,
                descripcion="Un pequeño kit para reparar objetos dañados.",
                apilable=True,
                cantidad=1,
                usos=1,
                reparable=False,
                accion_principal="Reparar"
            ),

        "Linterna":

            Objeto(
                nombre="Linterna",
                tipo="utilidad",
                peso=1,
                apilable=False,
                reparable=True,
                descripcion="Una linterna para explorar lugares oscuros.",
                accion_principal="Usar"
            ),

        "Pilas":

            Objeto(
                nombre="Pilas",
                tipo="utilidad",
                peso=0.5,
                descripcion="Pilas nuevas para dispositivos.",
                apilable=True,
                cantidad=1,
                usos=4,
                reparable=False,
                accion_principal="Recargar"
            ),

        "Caja de cerillas":

            Objeto(
                nombre="Caja de cerillas",
                tipo="utilidad",
                peso=0.25,
                descripcion="Una caja con 30 cerillas.",
                apilable=True,
                cantidad=1,
                usos=30
            ),

        # -------------------------
        # MATERIALES
        # -------------------------

        "Tela":

            Objeto(
                nombre="Tela",
                tipo="material",
                peso=0.5,
                descripcion="Un trozo de tela, útil para fabricar objetos.",
                apilable=True,
                cantidad=1,
                accion_principal="Usar"
            ),

        "Hierbas":

            Objeto(
                nombre="Hierbas",
                tipo="material",
                peso=0.5,
                descripcion="Hierbas medicinales de el campo.",
                apilable=True,
                cantidad=1,
                accion_principal="Usar"
            ),

        "Sal":

            Objeto(
                nombre="Sal",
                tipo="material",
                peso=0.25,
                descripcion="Un sobre de sal.",
                apilable=True,
                cantidad=1,
                accion_principal="Usar"
            ),

        "Levadura":

            Objeto(
                nombre="Levadura",
                tipo="material",
                peso=0.25,
                descripcion="Un sobre de Levadura.",
                apilable=True,
                cantidad=1,
                accion_principal="Usar"
            ),

        "Harina":

            Objeto(
                nombre="Harina",
                tipo="material",
                peso=0.5,
                descripcion="Un paquete de harina.",
                apilable=True,
                cantidad=1,
                accion_principal="Usar"
            ),

        "Cuerda":

            Objeto(
                nombre="Cuerda",
                tipo="material",
                peso=1,
                descripcion="Una cuerda resistente.",
                apilable=True,
                cantidad=1,
                accion_principal="Usar"
            ),

        "Piel":

            Objeto(
                nombre="Piel",
                tipo="material",
                peso=1,
                descripcion="Piel, puede utilizarse para fabricar equipo.",
                apilable=True,
                cantidad=1,
                accion_principal="Usar"
            ),

        "Madera":

            Objeto(
                nombre="Madera",
                tipo="material",
                peso=2,
                descripcion="Madera útil para fabricar objetos.",
                apilable=True,
                cantidad=1,
                accion_principal="Usar"
            ),

        "Metal":

            Objeto(
                nombre="Metal",
                tipo="material",
                peso=2,
                descripcion="Trozos de metal recuperados.",
                apilable=True,
                cantidad=1,
                accion_principal="Usar"
            ),

        "Piezas de metal":

            Objeto(
                nombre="Piezas de metal",
                tipo="material",
                peso=0.5,
                descripcion="Piezas metalicas de metal recuperado.",
                apilable=True,
                cantidad=1,
                accion_principal="Usar"
            ),

        "Tuberia":

            Objeto(
                nombre="Tuberia",
                tipo="material",
                peso=1.5,
                descripcion="Tuberia vieja de metal.",
                apilable=True,
                cantidad=1,
                accion_principal="Usar"
            ),

        "Muelle":

            Objeto(
                nombre="Muelle",
                tipo="material",
                peso=0.5,
                descripcion="Muelle de metal.",
                apilable=True,
                cantidad=1,
                accion_principal="Usar"
            ),

        "Tornillo":

            Objeto(
                nombre="Tornillo",
                tipo="material",
                peso=0.25,
                descripcion="Tornillo de metal.",
                apilable=True,
                cantidad=1,
                accion_principal="Usar"
            ),

        "Componentes electronicos":

            Objeto(
                nombre="Componentes electronicos",
                tipo="material",
                peso=0.5,
                descripcion="Componentes electronicos de dispositivos.",
                apilable=True,
                cantidad=1,
                accion_principal="Usar"
            ),



        # -------------------------
        # MOCHILAS
        # -------------------------

        "Mochila pequeña":

            Objeto(
                nombre="Mochila pequeña",
                tipo="mochila",
                peso=1,
                descripcion="Una mochila pequeña que aumenta la capacidad de carga en 15 kg.",
                capacidad=15,
                apilable=False,
                accion_principal="Equipar"
            ),

        "Mochila mediana":

            Objeto(
                nombre="Mochila mediana",
                tipo="mochila",
                peso=2,
                descripcion="Una mochila mediana que aumenta la capacidad de carga en 25 kg.",
                capacidad=25,
                apilable=False,
                accion_principal="Equipar"
            ),

        "Mochila grande":

            Objeto(
                nombre="Mochila grande",
                tipo="mochila",
                peso=2.5,
                descripcion="Una mochila grande que aumenta la capacidad de carga en 35 kg.",
                capacidad=35,
                apilable=False,
                accion_principal="Equipar"
            ),

        # -------------------------
        # OBJETOS DE HISTORIA
        # -------------------------

        "Radio":

            Objeto(
                nombre="Radio",
                tipo="historia",
                peso=1,
                descripcion="Una radio portátil que puede captar señales.",
                apilable=False,
                efecto=escuchar_radio,
                durabilidad=100,
                desgaste=5,
                reparable=True,
                accion_principal="Usar"
            ),

        "Mapa":

            Objeto(
                nombre="Mapa",
                tipo="historia",
                peso=0.25,
                descripcion="Un mapa de la ciudad.",
                efecto=consultar_mapa,
                apilable=False,
                durabilidad=100,
                desgaste=7,
                reparable=False,
                accion_principal="Consultar"
            ),

        # -------------------------
        # NOTAS DE HISTORIA
        # -------------------------

        # -------------------------
        # Bosque
        # -------------------------

        "Nota del bosque 1":

            Objeto(
                nombre="Nota del bosque 1",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota encontrada en el bosque.",
                efecto=crear_lector_nota(
                    "DIARIO DE UN SUPERVIVIENTE",
                    """
Pretendía alejarme de la ciudad
pero este bosque no hay muchas opciones,
pronto me quedaré sin comida.

Quizás haya algo util en la ciudad,
no puedo seguir aqui.
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),

        "Nota del bosque 2":

            Objeto(
                nombre="Nota del bosque 2",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota encontrada en el bosque.",
                efecto=crear_lector_nota(
                    "DIARIO DE UN SUPERVIVIENTE",
                    """
Todo el tiempo se escuchan ruidos estraños...

He conseguido cazar un jabalí para alimentarme
pero sin cerillas no hay forma de encender 
una hoguera para cocinar la carne,
será mejor ir a la ciudad,
allí intentaré hacer fuego.
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),
        # -------------------------
        # Cabaña
        # -------------------------

        "Nota de la cabaña 1":

            Objeto(
                nombre="Nota de la cabaña 1",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota encontrada en una cabaña.",
                efecto=crear_lector_nota(
                    "DIARIO DE UN SUPERVIVIENTE",
                    """
Llevamos varios días encerrados.

Los suministros empiezan a escasear
y cada vez escuchamos más ruidos fuera.

Ayer vi algo caminando entre los árboles.
No parecía una persona...

Tenemos que encontrar otro refugio.
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),

        "Nota de la cabaña 2":

            Objeto(
                nombre="Nota de la cabaña 2",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota encontrada en una cabaña.",
                efecto=crear_lector_nota(
                    "DIARIO DE UN SUPERVIVIENTE",
                    """
No podemos aguantar mas tiempo aquí.
Ya no nos quedan suministros y
mi hija ha empezado a enfermar.

He encontrado algunas hierbas medicinales
en el bosque, pero sera mejor ir al hospital.

Tenemos que encontrar otro refugio pronto.
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),
        # -------------------------
        # Gasolinera
        # -------------------------
        "Nota de la gasolinera":

            Objeto(
                nombre="Nota de la gasolinera",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota encontrada en la gasolinera.",
                efecto=crear_lector_nota(
                    "DIARIO DE UN SUPERVIVIENTE",
                    """
Hemos conseguido llegar hasta aquí.
Ya no hay electricidad ni agua,
las bombas de combustible no funcionan.

No se con cuantos locos nos hemos 
encontrado que intentaron arrebatarnos
lo poco que teníamos.

Estamos vivos de milagro,
será mejor conseguir mas munición.
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),

        # -------------------------
        # Taller mecanico
        # -------------------------
        "Nota del taller":

            Objeto(
                nombre="Nota del taller",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota encontrada en un taller mecanico.",
                efecto=crear_lector_nota(
                    "DIARIO DE UN SUPERVIVIENTE",
                    """
He encontrado algunas herramientas,
han sido útiles para reparar mis armas
que ya estaban bastante dañadas.

No se que haria sin mi pistola...
quizás pueda construir algo util
con las piezas que hay por aquí.
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),
        # -------------------------
        # Centro de ciudad
        # -------------------------
        "Nota centro de ciudad":

            Objeto(
                nombre="Nota centro de ciudad",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota encontrada en el centro de la ciudad.",
                efecto=crear_lector_nota(
                    "DIARIO DE UN SUPERVIVIENTE",
                    """
Aquí queda poco que saquear,
tengo la morál por los suelos...
será mejor que encuentre pronto
alguna caja de cigarrillos
y algo para hacer fuego.
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),
        # -------------------------
        # Bar
        # -------------------------
        "Nota del bar":

            Objeto(
                nombre="Nota del bar",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota encontrada en el bar.",
                efecto=crear_lector_nota(
                    "DIARIO DE UN SUPERVIVIENTE",
                    """
El alcohol me está sirviendo de poco,
será mejor que busque algo para comer.

Todavía quedaban cigarrillos en la
maquina de tabaco, ha sido tener suerte.
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),
        # -------------------------
        # Iglesia
        # -------------------------
        "Nota iglesia":

            Objeto(
                nombre="Nota iglesia",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota encontrada en la iglesia.",
                efecto=crear_lector_nota(
                    "DIARIO DE UN SUPERVIVIENTE",
                    """
Todavía no tengo claro que hago aquí,
lo que si tengo claro es que Dios
esta conmigo, de otra forma no seguiria
con vida, el camino no ha sido facil.

Sea como sea...
le doy gracias por seguir con vida,
otros compañeros no han tenido
tanta suerte...
Espero que descansen en paz.
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),
        # -------------------------
        # Comisaria
        # -------------------------
        "Informe policial 1":

            Objeto(
                nombre="Informe policial 1",
                tipo="historia",
                peso=0.01,
                descripcion="Un informe policial abandonado.",
                efecto=crear_lector_nota(
                    "INFORME POLICIAL",
                    """
Último comunicado.

La situación en la ciudad está fuera de control.

Las unidades disponibles deben abandonar
sus posiciones y dirigirse al punto de evacuación.

No sabemos cuánto tiempo podremos mantener
las comunicaciones.
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),
        # -------------------------
        # Hospital
        # -------------------------

        "Nota del hospital 1":

            Objeto(
                nombre="Nota del hospital 1",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota escrita con prisas.",
                efecto=crear_lector_nota(
                    "NOTA HOSPITAL",
                    """
Algo aquí no está bien,
ayer vi salir corriendo a el equipo
de medicos del laboratorio,
al parecer estaban probando algunos
medicamentos en un paciente
en estado critico.

Supongo que salió muy mal aquello,
saltaron las alarmas y se activó 
el cierre de seguridad de la sala.

Nadie ha dado ninguna explicación,
según dice el quipo:

SOLO HA SIDO UN PEQUEÑO INCIDENTE.
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),

        "Informe del hospital 1":

            Objeto(
                nombre="Informe del hospital 1",
                tipo="historia",
                peso=0.01,
                descripcion="Un informe médico deteriorado.",
                efecto=crear_lector_nota(
                    "INFORME MÉDICO",
                    """
Paciente número 033.

El paciente ha llegado con fiebre,
mareos y vomitos continuos.

No responde al tratamiento.

Se recomienda mantenerlo
bajo supervision constante.
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),

        "Informe del hospital 2":

            Objeto(
                nombre="Informe del hospital 2",
                tipo="historia",
                peso=0.01,
                descripcion="Un informe médico deteriorado.",
                efecto=crear_lector_nota(
                    "INFORME MÉDICO",
                    """
Paciente número 034.

Los síntomas han empeorado rápidamente.

El paciente presenta agresividad extrema,
pérdida de memoria y ausencia de respuesta
a estímulos externos.

Se recomienda aislamiento inmediato.
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),

        # -------------------------
        # Laboratorio
        # -------------------------
        "Informe del laboratorio 1":

            Objeto(
                nombre="Informe del laboratorio 1",
                tipo="historia",
                peso=0.01,
                descripcion="Un informe médico deteriorado.",
                efecto=crear_lector_nota(
                    "INFORME LABORATORIO",
                    """
Paciente número 035.

El paciente presenta agresividad extrema,
pérdida de memoria y las medidas de seguridad 
no están sirviendo para contenerlo,
no sabemos cuanto tiempo podremos mantenerlo
bajo control, su fuerza ya no es humana.

Se recomienda eliminarlo de inmediato.
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),
        # -------------------------
        # Centro comercial
        # -------------------------
        "Nota del centro comercial 1":

            Objeto(
                nombre="Nota del centro comercial 1",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota escrita con prisa.",
                efecto=crear_lector_nota(
                    "NOTA URGENTE",
                    """
No sabemos que está pasando,
la gente está saliendo corriendo
mientras hay otras personas 
que les están atacando sin motivos.
Algunos están incluso mordiendo! 
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),
        # -------------------------
        # Escuela
        # -------------------------
        "Nota de la escuela 1":

            Objeto(
                nombre="Nota de la escuela 1",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota encontrada en la escuela.",
                efecto=crear_lector_nota(
                    "Nota de los Profesores",
                    """
Están avisando por megafonía
que todo el mundo vuelva a sus casas
y que no salgan hasta nueva orden.
No sabemos que hacer con los niños,
los padres de algunos no responden
ni a las llamadas ni a los mensajes.
Los profesores no tenemos muy claro
qué debemos hacer. 
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),
        # -------------------------
        # Supermercado
        # -------------------------
        "Nota del supermercado":

            Objeto(
                nombre="Nota del supermercado",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota encontrada en el supermercado.",
                efecto=crear_lector_nota(
                    "Nota de el encargado",
                    """
La gente ha entrado a saquear,
se han llevado todo lo que ha podido
y los guardias no han podido hacer nada.

Tenemos que cerrar e irnos a casa,
las autoridades han avisado de que
nos quedemos en casa hasta nueva orden.

No se que estará ocurriendo pero parece grave. 
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),
        # -------------------------
        # Estacion de bomberos
        # -------------------------
        "Nota de la estación de bomberos":

            Objeto(
                nombre="Nota de la estación de bomberos",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota encontrada en la estación de bomberos.",
                efecto=crear_lector_nota(
                    "Nota de el jefe de bomberos",
                    """
Me han ordenado las autoridades
que envie a mis hombres a casa
hasta nueva orden,
esto no es normal, si hay una emergencia
deberíamos de estar apunto...

Parece que hay algo muy extraño,
no tiene ningún sentido una orden asi.
Dejaré algo preparado por si acaso...
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),
        # -------------------------
        # Camping
        # -------------------------
        "Nota del camping":

            Objeto(
                nombre="Nota del camping",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota encontrada en el camping.",
                efecto=crear_lector_nota(
                    "Nota de un turista",
                    """
Nos están echando de aquí.
No entiendo nada,
quieren cerrar el camping,
pero los hoteles también están cerrando.

Los aeropuertos han cancelado
todos los vuelos...

Lo mas sensato será acampar en las montañas.

                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),
        # -------------------------
        # Torre de radio
        # -------------------------
        "Nota de la torre de radio":

            Objeto(
                nombre="Nota de la torre de radio",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota ensangrentada encontrada en la torre.",
                efecto=crear_lector_nota(
                    "Nota de un superviviente",
                    """
Maldita sea! 
Casi todo el grupo ha caido por el camino,
los que quedamos estamos hambrientos...

Apenas se pueden encontrar suministros,
nos queda poca agua, comer algo es un lujo,
hay quien ha muerto de sed, 
otros se han vuelto completamente locos...
A mi unos cigarrillos consiguen 
mantenerme cuerdo, pero siempre se terminan.

He visto a gente atacar a otros
por intentar robarles algo de comida,
gente comiendo carne de los infectados 
y morir intentando simplemente alimentarse.

No se a donde iremos, esto parece
una continua huida.
                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),
        # -------------------------
        # Desguace
        # -------------------------
        "Nota del desguace":

            Objeto(
                nombre="Nota del desguace",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota encontrada en el desguace.",
                efecto=crear_lector_nota(
                    "Nota de un superviviente",
                    """
Todos los sitios son peligrosos,
saqueadores, vagabundos, infectados,
animales agresivos...

No existe un lugar seguro.

Mi pistola se rompió,
no pude repararla a tiempo.

Por suerte aquí hay algunas piezas
que puedo aprovechar,
solo necesito un lugar seguro
donde poder construir con tranquilidad.
Lo poco que puedo asegurar
es que es imposible enfrentarse
a los infectados sin armas...

La ultima vez que intenté defenderme
estando desarmado salí vivo de milagro,
no vuelvo a jugarme la vida así,
dar un paso en falso puede suponer
el fin de mi historia.

Me aseguraré de tener siempre algo apunto,
no hay otra opción viable.

                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),
        # -------------------------
        # Montaña
        # -------------------------
        "Nota de la montaña":

            Objeto(
                nombre="Nota de la montaña",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota tirada en la montaña.",
                efecto=crear_lector_nota(
                    "Nota de un turista",
                    """
Creíamos que podríamos estar aquí,
pero es imposible dormir por la noche.

Aquí no hay nada para comer,
estamos hambrientos!

Cuando se cruza un animal en mi camino
lo mato antes de que escape,
no hay muchas opciones para sobrevivir...
Comería cualquier carne
que no estuviera infectada,
con una hoguera puedo preparar 
casi cualquier cosa.

He visto una cueva aquí cerca,
quizás sea un buen refugio

                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),
        # -------------------------
        # Cueva montaña
        # -------------------------
        "Nota de la cueva":

            Objeto(
                nombre="Nota de la cueva",
                tipo="historia",
                peso=0.01,
                descripcion="Una nota temblorosa tirada en la cueva.",
                efecto=crear_lector_nota(
                    "Nota de un turista",
                    """
Este parecía un buen lugar,
NUNCA ESTUVE TAN EQUIVOCADO!

TENEMOS QUE IRNOS DE AQUÍ!

Si alguien encuentra esta nota...

HUYE DE AQUI AHORA MISMO!!

                    """
                ),
                apilable=False,
                accion_principal="Leer"
            ),

    }