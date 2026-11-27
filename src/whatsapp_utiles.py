from collections import namedtuple, Counter, defaultdict
from datetime import date, timedelta

# Nombres de los días de la semana
DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

Mensaje = namedtuple('Mensaje', ['fecha', 'hora', 'usuario', 'texto'])

def calcula_rango_fechas(mensajes: list[Mensaje])-> tuple[date, date] | None:
    """
    Devuelve el rango de fechas de los mensajes recibidos.

    Parametros:
    mensajes (list[Mensaje]): Lista de mensajes (ordenados cronológicamente).

    Devuelve:
    tuple[date, date] | None: Tupla con la fecha del primer y último mensaje, o None si la lista está vacía.
    """
    if not mensajes: 
        return None
    fecha1= (mensajes[0].fecha) #primero pones posición y luego el elemento de la namedtuple
    fecha2 =(mensajes[-1].fecha)
    return fecha1, fecha2

def filtra_mensajes_por_fechas(mensajes: list[Mensaje], fecha_inicio: date|None=None, fecha_fin: date|None=None) -> list[Mensaje]:
    """
    Filtra los mensajes comprendidos entre dos fechas (inclusive). Si
    alguna de las fechas es None, no se aplica ese límite.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.
    fecha_inicio (date|None): Fecha de inicio (inclusive) o None.
    fecha_fin (date|None): Fecha de fin (inclusive) o None.

    Devuelve:
    list[Mensaje]: Lista de mensajes filtrados.
    """
    res = []
    for i in mensajes:
        if (fecha_inicio == None or fecha_inicio <= i.fecha) and (fecha_fin== None or i.fecha <= fecha_fin):
            res.append(i)

    return res


def cuenta_mensajes_por_usuario(mensajes: list[Mensaje]) -> dict[str, int]:
    """
    Devuelve un diccionario con el número de mensajes por usuario.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, int]: Diccionario con el conteo de mensajes por usuario.
    """
    lista = []
    for i in mensajes:
        lista.append(i.hora)
    contador = Counter(lista)
    return contador

def cuenta_mensajes_por_hora(mensajes: list[Mensaje]) -> dict[int, int]:
    """
    Devuelve un diccionario con el número de mensajes por hora del día (0-23).

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[int, int]: Diccionario con el conteo de mensajes por hora.
    """    
    lista = []
    for i in mensajes:
        lista.append(i.hora.hour)
    contador = Counter(lista)
    return contador
    
def cuenta_mensajes_por_dia_semana(mensajes: list[Mensaje]) -> dict[str, int]:
    """
    Devuelve un diccionario con el número de mensajes por día de la semana.
    Las claves deben ser los nombres de los días: Lunes, Martes...

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, int]: Diccionario con el conteo de mensajes por día de la semana.
    """
    lista = []
    for j in mensajes:
        lista.append(DIAS_SEMANA[j.fecha.weekday()])
    conteo = Counter(lista)
    return conteo


def calcula_longitud_media_por_usuario(mensajes: list[Mensaje]) -> dict[str, float]:
    """
    Devuelve un diccionario con la longitud media de los mensajes por usuario.

    Parámetros: 
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, float]: Diccionario con la longitud media de los mensajes por usuario.
    """
    long_mensajes = defaultdict(float)
    contador_por_usuario = defaultdict(int)
    for i in mensajes:
        long_mensajes[i.usuario] += len(i.texto)
        contador_por_usuario[i.usuario] += 1
    for j in long_mensajes:
        long_mensajes[j] = long_mensajes[j]/contador_por_usuario[j]
    return long_mensajes


def detecta_dia_mas_activo(mensajes: list[Mensaje]) -> tuple[date, int]|None:
    """Devuelve una tupla (fecha, numero_mensajes) del día con más actividad.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    tuple[date, int]|None: Tupla con la fecha y el número de mensajes, o None si no hay mensajes.
    """
    fecha1 = defaultdict(int)
    if not mensajes:
        return None
    for i in mensajes:
        fecha1[i.fecha] += 1
    return max(fecha1.items(), key = lambda i: i[1])


def analiza_palabras_caracteristicas(mensajes: list[Mensaje], usuario: str, n: int = 100) -> list[tuple[str, int]]:
    """
    Devuelve una lista de tuplas (palabra, recuento) con las n palabras más características de un usuario.
    Los recuentos se calculan sumando las apariciones de las palabras en mensajes del usuario y restando las 
    apariciones de esas palabras en mensajes de otros usuarios.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.
    usuario (str): Nombre del usuario a analizar.
    n (int): Número de palabras más características a devolver.

    Devuelve:
    list[tuple[str, int]]: Lista de n tuplas (palabra, recuento) ordenadas por recuento descendente.
    """
    conteo = Counter()
    for i in mensajes:
        texto = (i.texto).lower().split()
        if i.usuario == usuario:
            conteo.update(texto)
        else:
            conteo.subtract(texto)
    return conteo.most_common(n)