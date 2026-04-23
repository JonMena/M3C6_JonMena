# ¿Para qué usamos Clases en Python?
En la Programación Orientada a Objetos una clase es una entidad abstracta que actúa como un plano o plantilla para la creación de objetos. Su función principal es agrupar datos y comportamientos relacionados con la lógica del objeto que queremos crear, facilitando la modularidad y la reutilización del código cada vez que lo queramos. Tendriamos diferentes conceptos fundamentales, tales como:

## Diferencia entre Clase e Instancia
**La Clase (El Plano)**: Es la definición. No existe físicamente en la memoria como un dato que se pueda usar, es solo el diseño. Define qué datos tendrá y qué sabrá hacer.

**La Instancia/Objeto (La Construcción)**: Es cuando usas ese plano para crear algo real. Puedes crear 100 usuarios diferentes usando la misma clase "Usuario".
</br></br>
```python
class Usuario:
```
↑ Esto es la forma mas basica de declarar una clase, simplemente añadiendo la palabra `class` y depues en nombre de la clase que se requiera seguido de dos puntos.

Dentro de la clase que se cree siempre se encontraran dos cosas:
- Atributos: Son variables que guardan información sobre el objeto.

Ejemplo en un Coche: color, marca, combustible.

- Métodos (Lo que HACE): Son funciones que definen el comportamiento del objeto.

Ejemplo en un Coche: arrancar(), frenar(), girar().

</br>
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
</br></br></br>


# ¿Qué método se ejecuta automáticamente cuando se crea una instancia de una clase?

En Python, el método que se ejecuta automáticamente al crear una instancia de una clase es el método `__init__`. Para seguir creando la clase, esta requerira de dos tipos de datos fundamentales: atributos y comportamientos.

Cuando invocamos una clase para crear un nuevo objeto, Python reserva un espacio en la memoria y, acto seguido, llama a este método para asignar valores a los atributos de esa instancia específica.

### Características Clave:
- **Ejecución Automática**: No es necesario llamar a objeto.__init__() manualmente; Python lo invoca en el momento exacto en que se escribe Clase().

 - **Método Dunder**: Su nombre comienza y termina con doble guion bajo, lo que indica que es un método especial del sistema con un comportamiento predefinido.

- **No devuelve valores**: El método __init__ no debe contener una sentencia return que devuelva algo distinto de `None`, ya que su única misión es configurar el objeto recién creado.

## El Parámetro self y los Argumentos
Para que el `__init__` funcione, requiere al menos un parámetro: `self`.

- `self`: Representa la memoria de lo que se está creando en ese preciso instante. Permite que los datos que pasamos como argumentos se queden unidos al objeto. Insertar `self` debe ser obligatorio para crear el objeto.

- **Argumentos adicionales**: Son los datos externos que el objeto necesita para ser único (por ejemplo, el nombre de un usuario o el precio de un producto).

Pongamos un ejemplo de como seria una clase `Pokemon`:

```python
class Pokemon:
    def __init__(self, nombre, tipo):#los datos que se quieren usar
        # Datos (Lo que es)
        self.nombre = nombre
        self.tipo = tipo

    # Comportamiento (Lo que hace)
    def atacar(self):
        print(f"¡{self.nombre} lanza un ataque de tipo {self.tipo}!")

# Uso
mi_pikachu = Pokemon("Pikachu", "Eléctrico")
mi_pikachu.atacar() # Devuelve: ¡Pikachu lanza un ataque de tipo Eléctrico!
```
↑ Aqui se puede observar como primero se le dan unos datos que podra utilizar el objeto en un futuro en el `__init__`, despues se le dice que iguale los datos recibidos y los guarde en el `self` para uso propio del objeto. Para finalizar, se crea el metodo **atacar** (añadiendole un self, como hay que añadirle a todos los metodos para que los datos se guarden) y crea la accion que se quiere realizará.
</br></br></br>

---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
</br></br></br>

# ¿Qué es un método dunder?
El término "Dunder" proviene de la abreviatura de "Double Underscore" (doble guion bajo). Son métodos especiales que Python utiliza para permitir que tus objetos se comporten de maneras específicas ante operaciones integradas del lenguaje. Se identifican fácilmente porque sus nombres siempre empiezan y terminan con dos guiones bajos.

No están diseñados para ser llamados directamente por el programador (como objeto.__init__()), sino que Python los invoca automáticamente cuando ocurre un evento específico (como crear un objeto, sumarlos o imprimirlos).

Se ha podido comprobar en las anteriores preguntas como funcionaba el metodo `__init__`, pero existen otros metodos dunder que pueden ser usados en una clase, como por ejemplo:

- `__str__`: Este método define qué debe devolver Python cuando alguien intenta ver el objeto como una cadena de texto.

    Ej:
    ```python
   class Usuario:
    def __init__(self, nombre_de_usuario, contraseña):
        self.nombre_de_usuario = nombre_de_usuario
        self.contraseña = contraseña
    def __str__(self):
        return f"Nombre: {self.nombre_de_usuario}, Contraseña: {self.contraseña}"
        
    usuario1 = Usuario("Jon",123456789)
    print(str(usuario1))
    ```
    ↑ Aqui se puede observar como todos los atributos del objeto usuario se han utilizado para crear un string mediante el `__str__` y depues escribiendo `str()` para devolver una frase personalizada.</br></br></br>



- `__len__`: Tú decides qué significa "length" (longitud) para tu clase. En una clase RedSocial podría ser el número de amigos y en una clase Carrito, el número de productos.

    ```python
    class Carrito:
        def __init__(self, productos):
            self.productos = productos # Es una lista

        def __len__(self):
            return len(self.productos)

    mi_compra = Carrito(["Pan", "Leche", "Huevos"])
    print(len(mi_compra)) # Devuelve: 3
    ```
    ↑ Aqui se observa como se ha usado este metodo para determinar el numero de objetos que habia en el carrito de la compra simplemente metiendo el objeto creado en el `len()`.
    </br></br></br>

- `__add__`: Define qué ocurre cuando "sumas" dos instancias. El primer objeto es `self` y el segundo es otro objeto. Es muy útil para combinar datos o colecciones.

    ```python
    class Saiyan:
        def __init__(self, nombre, fuerza):
            self.nombre = nombre
            self.fuerza = fuerza

        def __add__(self, otro):
            # self  -> es el Saiyan 1 (Goku)
            # otro -> es el Saiyan 2 (Vegeta)
            
            nuevo_nombre = f"Fusión de {self.nombre} y {otro.nombre}"
            nueva_fuerza = self.fuerza + otro.fuerza
            
            # Devolvemos un nuevo objeto con los datos combinados
            return Saiyan(nuevo_nombre, nueva_fuerza)

    # Uso
    goku = Saiyan("Goku", 9000)
    vegeta = Saiyan("Vegeta", 8500)

    fusion = goku + vegeta  # Aquí 'goku' es self y 'vegeta' es otro

    print(fusion.nombre) # Salida: Fusión de Goku y Vegeta
    print(fusion.fuerza) # Salida: 17500
    ```

    ↑ Aqui se puede observar como cogiendo como ejemplo los dos Saiyans Goku y Vegeta hemos podido unir tanto los nombre de los dos objetos como los puntos de poder que tenian. Aqui con sumar los dos objetos es suficiente, no hace falta usar un `add()`.
   </br></br></br>
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
</br>

# ¿Qué es una API?
Una API (Interfaz de Programación de Aplicaciones) es un conjunto de reglas, definiciones y protocolos que permite que dos aplicaciones de software se comuniquen entre sí. Actúa como un mensajero o intermediario que lleva una solicitud a un sistema y te devuelve una respuesta.

## El modelo Cliente-Servidor:
**Cliente**: Es la aplicación que hace la petición (por ejemplo, un móvil pidiendo el clima).

**API**: Es la puerta que el servidor deja abierta para recibir esa petición.

**Servidor**: Es el ordenador remoto que tiene la información y la envía de vuelta a través de la API.

Ej:
Google Maps en otras Apps: Cuando pides un Uber o un Glovo, la aplicación usa la API de Google Maps para mostrarte el mapa en lugar de haber construido ellos su propio mapa de todo el mundo.

![alt text](./imgs/image.png)
</br></br>

# ¿Qué es un decorador de python?
Un decorador es una función que recibe otra función como argumento y devuelve una versión mejorada o modificada de esa misma función. Es decir, permite añadirle funcionalidades a una función sin cambiar su código original.</br>
Un buen ejemplo seria una función que simplemente imprime un mensaje. Un decorador es como un papel de regalo que envuelve la función original. Puedes ejecutar código antes de que la función empiece y después de que termine, todo desde fuera de la función principal.

## La Sintaxis @
Aunque un decorador se puede aplicar manualmente, Python utiliza el símbolo **@** (llamado pie de azúcar o syntactic sugar) justo encima de la definición de la función que queremos decorar. Esto hace que el código sea mucho más limpio y fácil de leer.

```python
# Definición del decorador
def mi_decorador(funcion_original):
    def envoltura():
        print(">>> Registro: La función va a ejecutarse.")
        funcion_original()
        print(">>> Registro: La función ha terminado.")
    return envoltura

# Aplicación del decorador
@mi_decorador
def saludar():
    print("Hola, estoy ejecutando mi código principal.")

# Llamada a la función
saludar()
```
![alt text](./imgs/image-1.png)

↑ Aqui cuando llamas a saludar(), en realidad no estás llamando a la función original, sino a la envoltura que creó el decorador. El decorador "secuestró" la ejecución para añadir los mensajes de registro.

### ¿Para qué se usan en el mundo real?
Los decoradores son fundamentales en el desarrollo profesional por tres razones:

- **Autorización**: Verificar si un usuario tiene permiso antes de ejecutar una función (muy usado en Flask o Django).

- **Logging**: Guardar un historial de qué funciones se están usando y cuándo.

- **Temporizadores**: Medir cuánto tarda una función en procesar datos para optimizar el rendimiento.

# ¿Cuáles son los tres verbos de API?
En una arquitectura de API, los verbos definen la intención de la comunicación entre el cliente (el que pide) y el servidor (el que responde).

Y estos son:

**GET** (Obtener / Leer)
Es el verbo más utilizado. Se usa exclusivamente para consultar o pedir información al servidor sin modificar nada.

- Uso común: Ver el perfil de un usuario, listar productos en una tienda o buscar un mensaje.

- Ejemplo: Es como pedirle al camarero que te enseñe la carta. Solo miras la información.

![alt text](./imgs/get.png)

**POST** (Enviar / Crear)
Se utiliza para enviar datos nuevos al servidor con el fin de crear un recurso.

- Uso común: Registrar un nuevo usuario, enviar un formulario de contacto o publicar un comentario.

- Ejemplo: Es como darle tu pedido al camarero. Estás entregando información nueva para que la cocina cree un plato.

![alt text](./imgs/post.png)

**DELETE** (Eliminar / Borrar)
Se utiliza para quitar o destruir unos datos existentes en el servidor.

- Uso común: Borrar una foto de tu galería, eliminar una cuenta de usuario o cancelar un pedido.

- Ejemplo: Es pedirle al camarero que se lleve un plato de la mesa. Estás indicando que esos datos ya no deben estar ahí.</br></br>
    ![alt text](./imgs/delete.png)

**PUT**(Actualizar)
El verbo PUT se utiliza para enviar datos al servidor con la intención de actualizar o reemplazar unos datos que ya existen.

- Uso común: Editar tu nombre en el perfil, cambiar la descripción de una foto o actualizar el precio de un artículo.

- Ejemplo: Es como si en el restaurante te traen un zumo de naranja y tú lo querías de piña; le das el vaso al camarero y él te lo cambia por uno nuevo de piña. El vaso es el mismo hueco en tu mesa, pero el contenido ha cambiado.

![alt text](./imgs/put.png)
</br>

---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
</br></br>

# ¿Qué es Postman?
Postman es una plataforma colaborativa para el desarrollo y pruebas de APIs. Se utiliza principalmente como un cliente HTTP que permite a los desarrolladores enviar peticiones a un servidor y analizar las respuestas de forma visual, sin necesidad de escribir código adicional para las pruebas.

Su función básica es actuar como un intermediario entre el programador y el servidor. Permite configurar todos los elementos de una petición (el verbo como GET, POST,...) y muestra la respuesta detallada del servidor.

## Características Clave
- **Colecciones (Collections)**: Permite agrupar y organizar cientos de peticiones en carpetas. Es vital para mantener el orden en proyectos grandes.

- **Entornos (Environments)**: Facilita el cambio rápido entre diferentes servidores. Por ejemplo, puedes pasar de probar en "Local" (tu ordenador) a "Producción" (la web real) con un solo clic, cambiando automáticamente las URLs y las claves de acceso.

- **Automatización de Pruebas**: Permite escribir scripts en JavaScript para verificar automáticamente que el servidor responde correctamente (por ejemplo, comprobar que el código de estado es 200 ok).

- **Documentación**: Postman puede generar automáticamente páginas de documentación basadas en las peticiones guardadas, facilitando que otros programadores entiendan cómo usar la API.

Ej:

- Primero habria que insertar contenido con `POST` de esta manera en el body:

    ![alt text](./imgs/post2.png)

    ↑ Añadiendo contenido entre "{ }" mientras estamos en pantalla de "POST" seleccionado. Cuando todo este listo

- Para poder ver los datos que ya se han añadido habra que utilizar `GET` de esta manera:

    ![alt text](./imgs/get2.png)

    ↑ En la pantalla de "GET" se ponen los datos que se quieran encontrar en el body haciendo que cuando se presiona "Send" aparezcan en pantalla todos los que coinciden con lo escrito.

    Se pueden hacer busquedas generales de esa manera o tambien se pueden realizar busquedas individuales de esta manera:

    ![alt text](./imgs/getindiv.png)

    ↑ Cambiando los numeros de la seleccion el programa solo imprimirá la selección que coincida con el indice que tenga el dato en vez de todos los datos a la vez.

- Para eliminar datos podemos usar `DELETE` usando un mecanismo parecido al `GET`:

![alt text](./imgs/delete2.png)

↑ Simplemente hay que seleccionar el dato que se quiera seleccionandolo con un indice y despues se pulsa "send" para borrar definitivamente los datos deseados.

- Y por ultimo para editar los datos añadidos anteriormente se podra usar el `PUT`:
![alt text](image.png)

↑ Aqui se añaden los datos modificados de forma en la que al apretar "send" se cambian por los datos seleccionados por el "index", en este caso el 1. </br>

---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
</br>

# ¿Qué es el polimorfismo?

En computación, se refiere a la capacidad de diferentes objetos de responder de manera distinta ante un mismo mensaje o llamado a un método.</br></br>
El polimorfismo permite que una función, un objeto o un método se comporte de manera diferente según la clase del objeto que lo invoque. Esto significa que se puede escribir código que interactúe con diversos tipos de objetos de forma genérica, siempre y cuando todos compartan una interfaz o un nombre de método común.

## Tipos de Polimorfismo en Python
- **Polimorfismo mediante Herencia**
Ocurre cuando varias subclases heredan de una clase padre y modifican o sobrescriben el comportamiento de uno de sus métodos. El programa puede tratar a todos esos objetos como si fueran del tipo padre, pero cada uno ejecutará su propia versión del método.

- **Polimorfismo de "Duck Typing"**
Es característico de Python. Por lo visto se basa en que: "Si camina como un pato y grazna como un pato, entonces es un pato". No importa la jerarquía de clases, si dos objetos diferentes tienen un método con el mismo nombre, Python permitirá ejecutarlos igualmente.

Ej:
Pongamos de ejemplo un sistema de pagos:

```python
class TarjetaCredito:
    def procesar(self):
        return "Procesando pago con tarjeta (conectando al banco...)"

class Efectivo:
    def procesar(self):
        return "Procesando pago en efectivo (abriendo caja fuerte...)"

# Función polimórfica: acepta cualquier objeto que tenga el método .procesar()
def ejecutar_cobro(metodo_pago):
    print(metodo_pago.procesar())

# Uso
pago1 = TarjetaCredito()
pago2 = Efectivo()

ejecutar_cobro(pago1) # Salida: Procesando pago con tarjeta...
ejecutar_cobro(pago2) # Salida: Procesando pago en efectivo...
```


## Ventajas para la Arquitectura de Software
- **Escalabilidad**: Puedes añadir nuevos tipos de pago (como Cripto o PayPal) sin modificar la función ejecutar_cobro. Solo necesitas que la nueva clase tenga un método llamado procesar().

- **Mantenibilidad**: Reduce la necesidad de usar condicionales complejos (if/else, por ejemplo) para preguntar de qué tipo es cada objeto.

- **Abstracción**: Permite al programador centrarse en qué hace el objeto, no en cómo lo hace internamente.</br>

---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
---------------------------------------------------------------------
</br>

# ¿Es MongoDB una base de datos SQL o NoSQL?
MongoDB es una base de datos NoSQL.

Definición: A diferencia de las bases de datos tradicionales que usan tablas fijas (SQL), MongoDB es una base de datos orientada a documentos. Esto significa que guarda la información en un formato muy parecido al JSON, lo que la hace extremadamente flexible.

![alt text](./imgs/mongo.png)

Uso común: Aplicaciones móviles, redes sociales o sistemas de Big Data donde la información cambia rápido y no siempre tiene la misma estructura.

Ejemplo: 

SQL es como un archivador de oficina: cada dato tiene que ir en su fila y columna exacta de una tabla. Si intentas guardar algo que no encaja en la estructura, el sistema da error.

NoSQL (MongoDB) es como una carpeta de anillas: puedes meter hojas de diferentes tamaños, fotos o notas. Es flexible y se adapta a lo que necesites guardar en cada momento.

![alt text](./imgs/mongodb.png)