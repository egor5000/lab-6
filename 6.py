import math
import timeit
import pandas as pd
import matplotlib.pyplot as plt

def F_recursive(n):
    if n == 1:
        return 1
    if n > 1 and n % 2 == 1:
        return math.factorial(n + 1)
    sign = -1 if n % 2 else 1
    return sign * (F_recursive(n - 1) / math.factorial(2 * n) - (3 * n - 2))


def F_iterative(n):
    if n == 1:
        return 1
    f_prev = 1  
    factorial_2n = math.factorial(2)    
    factorial_n1 = math.factorial(2)    

    for i in range(2, n + 1):
        factorial_n1 *= (i + 1)
        if i % 2 == 1:
            f_current = factorial_n1
        else:
            factorial_2n *= (2 * i) * (2 * i - 1)
            sign = -1 if i % 2 else 1
            f_current = sign * (f_prev / factorial_2n - (3 * i - 2))
        f_prev = f_current

    return f_prev

results = []
max_n = 25
for n in range(1, max_n + 1):
    t_rec = timeit.timeit(lambda: F_recursive(n), number=1000)
    t_itr = timeit.timeit(lambda: F_iterative(n), number=1000)
    results.append((n, t_rec, t_itr))

df = pd.DataFrame(results, columns=['n', 'Recursive Time (s)', 'Iterative Time (s)'])
print("Результаты сравнения (1000 запусков):")
print(df.to_string(index=False))

boundary = None
for n, t_rec, t_itr in results:
    if t_rec > t_itr:
        boundary = n
        break
if boundary:
    print(f"\nГраница производительности: при n < {boundary} рекурсивный метод быстрее, при n >= {boundary} итеративный быстрее.")
else:
    print(f"\nРекурсивный метод быстрее итеративного для всех n до {max_n}.")

plt.figure(figsize=(10, 6))
plt.plot(df['n'], df['Recursive Time (s)'], label='Recursive', marker='o')
plt.plot(df['n'], df['Iterative Time (s)'], label='Iterative', marker='s')
plt.title('Сравнение времени выполнения рекурсивного и итеративного подхода')
plt.xlabel('n')
plt.ylabel('Time (s)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
