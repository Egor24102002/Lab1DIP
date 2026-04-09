import numpy as np

a=np.random.randint(0,5,size=(4,5))
b=np.random.randint(0,5,size=(4,5))

print("Матрица A:")
print(a)

print("\nМатрица B:")
print(b)

res_indices=np.argwhere(a==b)

print("\n Совпадающие элементы:")
for i,j in res_indices:
    print(f"Индекс({i},{j})->значение {a[i,j]} ")

