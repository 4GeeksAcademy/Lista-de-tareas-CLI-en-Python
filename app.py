import csv
import os

# Archivo donde se guardan las tareas
TODO_FILE = "todos.csv"

# Lista en memoria para almacenar las tareas
todos = []


def add_one_task(title):
    """Agrega una nueva tarea a la lista en memoria."""
    todos.append(title)
    print(f'✅ Tarea agregada: "{title}"')


def print_list():
    """Muestra todas las tareas con posiciones numéricas."""
    if not todos:
        print("📭 No hay tareas pendientes.")
        return

    print("\n📋 Lista de tareas:")
    print("-" * 30)
    for i, task in enumerate(todos, start=1):
        print(f"{i}. {task}")
    print("-" * 30)


def delete_task(number_to_delete):
    """Elimina una tarea por su posición en la lista (1-indexed)."""
    if not todos:
        print("📭 No hay tareas para eliminar.")
        return

    if number_to_delete < 1 or number_to_delete > len(todos):
        print(f"❌ Error: la posición {number_to_delete} no existe.")
        return

    removed = todos.pop(number_to_delete - 1)
    print(f'🗑️  Tarea eliminada: "{removed}"')


def save_todos():
    """Guarda las tareas actuales en el archivo todos.csv."""
    with open(TODO_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["title"])
        for task in todos:
            writer.writerow([task])
    print(f'💾 Tareas guardadas en "{TODO_FILE}" ({len(todos)} tareas).')


def load_todos():
    """Carga las tareas desde el archivo todos.csv hacia la memoria."""
    global todos

    if not os.path.exists(TODO_FILE):
        print(f'⚠️  No se encontró el archivo "{TODO_FILE}".')
        return

    todos.clear()
    with open(TODO_FILE, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            todos.append(row["title"])

    print(f'📂 Tareas cargadas desde "{TODO_FILE}" ({len(todos)} tareas).')


def show_menu():
    """Muestra el menú de opciones disponibles."""
    print("\n" + "=" * 40)
    print("       📝 GESTOR DE TAREAS CLI")
    print("=" * 40)
    print("1. Agregar tarea")
    print("2. Listar tareas")
    print("3. Eliminar tarea")
    print("4. Guardar tareas")
    print("5. Cargar tareas")
    print("6. Salir")
    print("=" * 40)


def main():
    """Bucle principal de la aplicación."""
    # Cargar tareas automáticamente al iniciar si existe el archivo
    if os.path.exists(TODO_FILE):
        load_todos()

    while True:
        show_menu()
        try:
            option = input("👉 Selecciona una opción (1-6): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\n👋 ¡Hasta luego!")
            break

        if option == "1":
            title = input("📝 Título de la tarea: ").strip()
            if title:
                add_one_task(title)
            else:
                print("⚠️  El título no puede estar vacío.")

        elif option == "2":
            print_list()

        elif option == "3":
            print_list()
            if todos:
                try:
                    num = int(input("🔢 Número de tarea a eliminar: ").strip())
                    delete_task(num)
                except ValueError:
                    print("❌ Debes ingresar un número válido.")

        elif option == "4":
            save_todos()

        elif option == "5":
            load_todos()

        elif option == "6":
            print("👋 ¡Hasta luego!")
            break

        else:
            print("❌ Opción no válida. Intenta del 1 al 6.")


if __name__ == "__main__":
    main()