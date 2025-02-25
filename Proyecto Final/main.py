class Libro:
    """
    Clase que representa un libro en el sistema de biblioteca.
    Contiene información básica del libro y métodos para gestionar su estado.
    """

    def __init__(self, titulo, autor, isbn):
        """
        Constructor que inicializa un objeto Libro con sus atributos principales.

        Parámetros:
            titulo (str): Título del libro
            autor (str): Nombre del autor del libro
            isbn (str): Código ISBN único que identifica al libro
        """
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = True  # Por defecto, el libro está disponible para préstamo

    def agregar(self, biblioteca):
        """
        Agrega una copia del libro actual a la biblioteca.

        Parámetros:
            biblioteca (list): Lista que contiene todos los libros de la biblioteca
        """
        nuevo_libro = Libro(self.titulo, self.autor, self.isbn)  # Crea una nueva instancia del libro
        biblioteca.append(nuevo_libro)  # Añade el nuevo libro a la lista de la biblioteca
        print("Libro agregado con éxito.")

    def prestar(self, biblioteca):
        """
        Marca un libro como prestado si está disponible.
        Busca el libro por ISBN en la biblioteca.

        Parámetros:
            biblioteca (list): Lista que contiene todos los libros de la biblioteca
        """
        for libro in biblioteca:  # Recorre todos los libros de la biblioteca
            if libro.isbn == self.isbn:  # Compara el ISBN para encontrar el libro correcto
                if libro.disponible:  # Verifica si el libro está disponible
                    libro.disponible = False  # Marca el libro como no disponible (prestado)
                    print("Libro prestado con éxito.")
                else:
                    print("El libro ya está prestado.")
                return  # Sale de la función una vez encontrado el libro
        print("Libro no encontrado.")  # Si no encuentra el libro, muestra un mensaje

    def devolver(self, biblioteca):
        """
        Marca un libro como disponible si estaba prestado.
        Busca el libro por ISBN en la biblioteca.

        Parámetros:
            biblioteca (list): Lista que contiene todos los libros de la biblioteca
        """
        for libro in biblioteca:  # Recorre todos los libros de la biblioteca
            if libro.isbn == self.isbn:  # Compara el ISBN para encontrar el libro correcto
                if not libro.disponible:  # Verifica si el libro está prestado
                    libro.disponible = True  # Marca el libro como disponible (devuelto)
                    print("Libro devuelto con éxito.")
                else:
                    print("El libro ya estaba disponible.")
                return  # Sale de la función una vez encontrado el libro
        print("Libro no encontrado.")  # Si no encuentra el libro, muestra un mensaje

    def mostrar(self, biblioteca):
        """
        Muestra todos los libros de la biblioteca con su información y estado.
        También devuelve una lista con todos los libros.

        Parámetros:
            biblioteca (list): Lista que contiene todos los libros de la biblioteca

        Returns:
            list: Lista con todos los libros de la biblioteca
        """
        libros_lista = []  # Inicializa una lista para devolver los libros
        for libro in biblioteca:  # Recorre todos los libros de la biblioteca
            estado = "Sí" if libro.disponible else "No"  # Convierte el booleano a texto para mostrar
            print(f"- {libro.titulo} ({libro.autor}) - ISBN: {libro.isbn} - Disponible: {estado}")
            libros_lista.append(libro)  # Añade el libro a la lista de retorno
        return libros_lista  # Devuelve la lista con todos los libros

    def buscar(self, biblioteca):
        """
        Busca un libro específico por ISBN y muestra su información.

        Parámetros:
            biblioteca (list): Lista que contiene todos los libros de la biblioteca
        """
        for libro in biblioteca:  # Recorre todos los libros de la biblioteca
            if libro.isbn == self.isbn:  # Compara el ISBN para encontrar el libro correcto
                estado = "Sí" if libro.disponible else "No"  # Convierte el booleano a texto para mostrar
                print(f"- {libro.titulo} ({libro.autor}) - ISBN: {libro.isbn} - Disponible: {estado}")
                return  # Sale de la función una vez encontrado el libro
        print("Libro no encontrado.")  # Si no encuentra el libro, muestra un mensaje


def main():
    """
    Función principal que ejecuta el programa de gestión de biblioteca.
    Presenta un menú interactivo con opciones para gestionar los libros.
    """
    biblioteca = []  # Inicializa una lista vacía para almacenar los libros

    while True:  # Bucle infinito para mantener el programa en ejecución hasta que el usuario decida salir
        # Muestra el menú de opciones
        print("\nBienvenido al Sistema de Gestión de Biblioteca")
        print("1. Agregar libro")
        print("2. Prestar libro")
        print("3. Devolver libro")
        print("4. Mostrar libros")
        print("5. Buscar")
        print("6. Salir")

        opcion = input("Elige una opción: ")  # Captura la elección del usuario

        # Procesa la opción seleccionada
        if opcion == '1':  # Agregar libro
            titulo = input("Título: ")  # Solicita el título del libro
            autor = input("Autor: ")  # Solicita el autor del libro
            isbn = input("ISBN: ")  # Solicita el ISBN del libro
            libro = Libro(titulo, autor, isbn)  # Crea una nueva instancia de Libro
            libro.agregar(biblioteca)  # Llama al método para agregar el libro
        elif opcion == '2':  # Prestar libro
            isbn = input("Ingresa el ISBN: ")  # Solicita el ISBN del libro a prestar
            libro_buscado = Libro("", "", isbn)  # Crea un objeto temporal solo con el ISBN
            libro_buscado.prestar(biblioteca)  # Llama al método para prestar el libro
        elif opcion == '3':  # Devolver libro
            isbn = input("Ingresa el ISBN: ")  # Solicita el ISBN del libro a devolver
            libro_devuelto = Libro("", "", isbn)  # Crea un objeto temporal solo con el ISBN
            libro_devuelto.devolver(biblioteca)  # Llama al método para devolver el libro
        elif opcion == '4':  # Mostrar todos los libros
            libro = Libro("", "", "")  # Crea un objeto temporal sin información específica
            libro.mostrar(biblioteca)  # Llama al método para mostrar todos los libros
        elif opcion == '5':  # Buscar libro
            isbn = input("Ingresa el ISBN: ")  # Solicita el ISBN del libro a buscar
            libro_buscado = Libro("", "", isbn)  # Crea un objeto temporal solo con el ISBN
            libro_buscado.buscar(biblioteca)  # Llama al método para buscar el libro
        elif opcion == '6':  # Salir del programa
            print("Saliendo del programa...")
            break  # Rompe el bucle infinito para terminar el programa
        else:  # Opción inválida
            print("Opción inválida, por favor elige una opción válida.")


# Punto de entrada del programa
if __name__ == "__main__":  # Verifica si el script se está ejecutando directamente
    main()  # Llama a la función principal para iniciar el programa