# Napisati program koji predstavlja interceptor za logovanje koristeći dekorator koji beleži ulazak i
# izlazak iz bilo koje funkcije koju dekoriše. Log treba da uključuje ime funkcije, prosleđene argumente
# i povratnu vrednost.

def log_interceptor(func):
    def wrapper(*args, **kwargs):
        print(f"[ULAZ] Funkcija: {func.__name__}")
        print(f"Argumenti: args={args}, kwargs={kwargs}")

        result = func(*args, **kwargs)

        print(f"[IZLAZ] Funkcija: {func.__name__}")
        print(f"Povratna vrednost: {result}")
        print("-" * 40)

        return result
    return wrapper


@log_interceptor
def saberi(a, b):
    return a + b


@log_interceptor
def pozdrav(ime):
    return f"Zdravo, {ime}!"

saberi(3, 5)
pozdrav("Nemanja")