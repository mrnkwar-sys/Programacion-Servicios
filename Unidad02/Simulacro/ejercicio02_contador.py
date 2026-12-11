import multiprocessing

def increase_counter(counter, lock, repetitions):
    for _ in range(repetitions):
        with lock:
            counter.value += 1

if __name__ == "__main__":
    counter = multiprocessing.Value("i", 0)
    #El Lock evita que varios procesos modifiquen el contador a la vez (condición de carrera)
    lock = multiprocessing.Lock()
    procesos = []

    for _ in range(4):
        p = multiprocessing.Process(target=increase_counter, args=(counter, lock, 500))
        procesos.append(p)
        p.start()

    for p in procesos:
        p.join()

    print("Resultado esperado: 2000")
    print("Resultado obtenido:", counter.value)