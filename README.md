#  Tortugas Inteligentes (Versión Orientada a Objetos)

En este segundo ejercicio, mejoramos el código anterior. Pasamos de tener una sola caja de herramientas a tener un **molde** para crear tantas tortugas como queramos.

### ¿Qué hay de nuevo aquí?
La gran diferencia es que ahora usamos **Clases y Objetos**. 

1. **Cada tortuga es independiente**: Si creas dos tortugas (llamémoslas T1 y T2), cada una recuerda su propia posición. Si mueves a T1, T2 se queda en su sitio. ¡Ya no se confunden entre ellas!.
2. **Encapsulamiento**: Esto suena difícil, pero solo significa que la "memoria" de la posición ahora vive dentro de cada tortuga (`self.posicion_x`) y no tirada por el código como una variable global.
3. **Código más limpio**: Es mucho más fácil de leer y de ampliar en el futuro.

### ¿Cómo lo probamos?
En el archivo `main.py`, fabricamos dos tortugas distintas y las movemos a distancias diferentes para demostrar que cada una es dueña de su propio camino.

### Estructura del proyecto
* **mini_turtle_oo/**: La nueva carpeta con el diseño mejorado.
* **turtle_class.py**: Aquí está el "molde" (la clase) de la tortuga.
* **main.py**: El script donde creamos los objetos y vemos la magia de la independencia.
