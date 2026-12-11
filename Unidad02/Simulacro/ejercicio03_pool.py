from multiprocessing import Pool

def sum_even_numbers(limit):
    sum_numbers = sum(range(2, limit+1, 2))
    
    return sum_numbers

if __name__ == "__main__":
    limits = [10, 15, 20, 25]
    with Pool(processes=2) as pool:
        resultados = pool.map(sum_even_numbers, limits)
        
    for limit, resultado in zip(limits, resultados):
        print(f"{limit} -> {resultado}")
        
    resultado_final = sum(resultados)
    
    print(f"SUMA FINAL: {resultado_final}")