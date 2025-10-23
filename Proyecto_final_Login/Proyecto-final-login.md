### **Enunciado del Ejercicio: Creación de un Formulario de Login**

#### **1. El Rol que Debes Asumir**

Imagina que eres un desarrollador junior. Un cliente te pide crear una página de inicio de sesión (login) muy sencilla para un sistema interno. La seguridad de la contraseña no es crítica en esta fase, ya que es solo un prototipo. Lo importante es que la experiencia del usuario sea clara.

#### **2. La Necesidad del Cliente (La Petición)**

El cliente te ha enviado los siguientes requisitos:

"Necesito una página web con lo siguiente:

*   Un título que diga **'Acceso restringido'**.
*   Un campo para que el usuario escriba su **nombre de usuario**.
*   Un campo para que el usuario escriba su **contraseña**. Por favor, que no se vean las letras al escribir.
*   Un botón que diga **'Entrar'**.
*   Un espacio debajo del botón donde podamos mostrar mensajes al usuario.

La lógica de funcionamiento es simple:

1.  Si el usuario escribe `admin` y la contraseña es `1234`, debe aparecer el mensaje **'Acceso concedido'** en color **verde**.
2.  Si los datos son incorrectos, debe aparecer el mensaje **'Usuario o contraseña incorrectos'** en color **rojo**.
3.  ¡Importante! La página **no debe recargarse** al pulsar el botón."

#### **3. Tu Tarea**

Tu trabajo se divide en dos partes:

**Parte A: El Prompt para la IA (Ingeniería de Prompts)**

*   Tu primera tarea es escribir en un editor de texto el **prompt exacto** que le darías a una IA generadora de código para que construya esta página.
*   Sé lo más específico posible. Incluye todos los detalles que te ha dado el cliente: los textos, los nombres de usuario/contraseña, los colores de los mensajes y el requisito de que la página no se recargue. Un buen prompt es la clave para un buen resultado.

**Parte B: La Implementación Manual**

*   Ahora, crea tú mismo un archivo HTML que resuelva la petición del cliente.
*   Puedes usar `solucion-C-inicial.html` o `solucion-C.html` como plantilla o guía de las buenas prácticas que hemos aprendido:
    *   Usa `addEventListener` para manejar el clic del botón.
    *   Usa `event.preventDefault()` para evitar que la página se recargue.
    *   Usa `document.getElementById()` para seleccionar los elementos.
    *   Usa `textContent` para escribir los mensajes.

**Pistas para la implementación:**

*   Para que la contraseña no sea visible, el `input` debe ser de tipo `type="password"`.
*   Para cambiar el color de un texto, puedes usar la propiedad `style` del elemento. Por ejemplo: `miElemento.style.color = 'red';`.
*   Necesitarás una estructura `if...else` en tu JavaScript para comprobar si el usuario y la contraseña son correctos. 