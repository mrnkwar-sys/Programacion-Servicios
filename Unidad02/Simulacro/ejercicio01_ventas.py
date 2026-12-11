import multiprocessing
import os

def calculate_sales(store_name, amounts, result_queue):
    total = sum(amounts)
    result_queue.put((store_name, total, os.getpid()))
    
if __name__ == "__main__":
    sales_by_store = {
        "Centro": [120, 80, 50],
        "Nervion": [45, 60, 125],
        "Triana": [90, 110, 75]

    }
    
    result_queue = multiprocessing.Queue()
    procesos = []

    for store_name, amounts in sales_by_store.items():
        p = multiprocessing.Process(
            target=calculate_sales,
            args=(store_name, amounts, result_queue)
        )
        procesos.append(p)
        p.start()
        
    resultados_guardados = {}
    for _ in procesos:
        store_name, total, pid = result_queue.get()
        resultados_guardados[store_name] = (total, pid)
    
    total_general = 0
    mejor_tienda = ""
    max_ventas = -1
    
    for tienda in ["Centro", "Nervion", "Triana"]:
        total, pid = resultados_guardados[tienda]
        print(f"{tienda}: {total} euros (PID: {pid})")
        total_general += total
        
        if total > max_ventas:
            max_ventas = total
            mejor_tienda = tienda
    
    print(f"TOTAL GENERAL: {total_general} euros")
    print(f"TIENDA CON MÁS VENTAS: {mejor_tienda} ({max_ventas} euros)")
    
    for p in procesos:
        p.join()