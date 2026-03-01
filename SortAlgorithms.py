import tkinter as tk
import random
import time

# Ad Soyad: Okan YÖRÜK
# No: 22100011067

def bubble_sort(dizi, adımlar, karsilastirilanlar):
    n = len(dizi)
    for i in range(n):
        for j in range(0, n - i - 1):
            karsilastirilanlar.append((j, j + 1))
            if dizi[j] < dizi[j + 1]:
                dizi[j], dizi[j + 1] = dizi[j + 1], dizi[j]
            adımlar.append(dizi.copy())
        karsilastirilanlar.append((-1, n - i - 1))
    karsilastirilanlar.append((-1, -1))

def selection_sort(dizi, adımlar, karsilastirilanlar):
    n = len(dizi)
    for i in range(n):
        max_idx = i
        for j in range(i + 1, n):
            karsilastirilanlar.append((max_idx, j))
            if dizi[j] > dizi[max_idx]:
                max_idx = j
        dizi[i], dizi[max_idx] = dizi[max_idx], dizi[i]
        adımlar.append(dizi.copy())
        karsilastirilanlar.append((-1, i))  # Sıralanan barın indeksini belirt
    karsilastirilanlar.append((-1, -1))

def insertion_sort(dizi, adımlar, karsilastirilanlar):
    for i in range(1, len(dizi)):
        key = dizi[i]
        j = i - 1
        while j >= 0 and key > dizi[j]:
            karsilastirilanlar.append((j, j + 1))
            dizi[j + 1] = dizi[j]
            j -= 1
        dizi[j + 1] = key
        adımlar.append(dizi.copy())
        karsilastirilanlar.append((-1, i))
    karsilastirilanlar.append((-1, -1))

def merge_sort(dizi, adımlar, karsilastirilanlar):
    def merge(left, right, start):
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            karsilastirilanlar.append((start + i, start + len(left) + j))
            if left[i] > right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged

    if len(dizi) > 1:
        mid = len(dizi) // 2
        left = merge_sort(dizi[:mid], adımlar, karsilastirilanlar)
        right = merge_sort(dizi[mid:], adımlar, karsilastirilanlar)
        merged = merge(left, right, len(dizi) - len(left) - len(right))
        dizi[:len(merged)] = merged
        adımlar.append(dizi.copy())
    return dizi

def heapify(dizi, n, i, adımlar, karsilastirilanlar):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n:
        karsilastirilanlar.append((i, left))
        if dizi[left] > dizi[largest]:
            largest = left
    if right < n:
        karsilastirilanlar.append((i, right))
        if dizi[right] > dizi[largest]:
            largest = right

    if largest != i:
        dizi[i], dizi[largest] = dizi[largest], dizi[i]
        adımlar.append(dizi.copy())
        heapify(dizi, n, largest, adımlar, karsilastirilanlar)

def heap_sort(dizi, adımlar, karsilastirilanlar):
    n = len(dizi)
    for i in range(n // 2 - 1, -1, -1):
        heapify(dizi, n, i, adımlar, karsilastirilanlar)
    for i in range(n - 1, 0, -1):
        dizi[i], dizi[0] = dizi[0], dizi[i]
        adımlar.append(dizi.copy())
        karsilastirilanlar.append((-1, i))
        heapify(dizi, i, 0, adımlar, karsilastirilanlar)
    karsilastirilanlar.append((-1, -1))

def counting_sort(dizi, exp, adımlar, karsilastirilanlar):
    n = len(dizi)
    output = [0] * n
    count = [0] * 10

    for i in range(n):
        index = dizi[i] // exp
        count[index % 10] += 1
    for i in range(1, 10):
        count[i] += count[i - 1]

    i = n - 1
    while i >= 0:
        index = dizi[i] // exp
        output[count[index % 10] - 1] = dizi[i]
        count[index % 10] -= 1
        i -= 1

    for i in range(n):
        karsilastirilanlar.append((i, i))
        dizi[i] = output[i]
        adımlar.append(dizi.copy())

def radix_sort(dizi, adımlar, karsilastirilanlar):
    max_val = max(dizi)
    exp = 1
    while max_val // exp > 0:
        counting_sort(dizi, exp, adımlar, karsilastirilanlar)
        exp *= 10
    karsilastirilanlar.append((-1, -1))

def sutun_ciz(dizi, canvas, karsilastirilanlar, sorted_index):
    canvas.delete("all")
    canvas_width = 600
    canvas_height = 400
    padding = 20
    bar_width = (canvas_width - 2 * padding) / len(dizi)
    max_height = max(dizi)

    for i, val in enumerate(dizi):
        x0 = padding + i * bar_width
        y0 = canvas_height - (val / max_height) * (canvas_height - padding)
        x1 = x0 + bar_width * 0.8
        y1 = canvas_height

        if i == karsilastirilanlar[0] or i == karsilastirilanlar[1]:
            color = "red"
        elif i <= sorted_index:
            color = "green"
        else:
            color = "blue"

        canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="black")
        canvas.create_text(x0 + bar_width / 2, y0 - 10, text=str(val), fill="black")

def siralamayi_gorsellestir(dizi, adımlar, karsilastirilanlar, canvas):
    sorted_index = -1
    for i, adım in enumerate(adımlar):
        karsilastirma = karsilastirilanlar[i]
        if karsilastirma[1] != -1:
            sorted_index = karsilastirma[1]
        sutun_ciz(adım, canvas, karsilastirma, sorted_index)
        time.sleep(0.2)
        canvas.update()

    sutun_ciz(adımlar[-1], canvas, (-1, -1), len(dizi) - 1)
    canvas.update()


def siralamaya_basla():
    def siralama_uygulama(sort_function):
        if data_var.get() == "Kullanıcı Sayı Girişi":
            kullanici_girisi = entry.get()
            dizi = list(map(int, kullanici_girisi.split()))
        else:
            dizi = [random.randint(10, 100) for _ in range(10)]

        adımlar = []
        karsilastirilanlar = []
        sort_function(dizi.copy(), adımlar, karsilastirilanlar)
        siralamayi_gorsellestir(dizi, adımlar, karsilastirilanlar, canvas)

    root = tk.Tk()
    root.title("Sıralama Algoritmasi")

    tk.Label(root, text="Sayı Seçimi").pack()
    data_var = tk.StringVar(value="Kullancı Sayı Girişi")
    tk.OptionMenu(root, data_var, "Kullancı Sayı Girişi", "Random Sayılar").pack()

    tk.Label(root, text="10 sayı girin (Boşluk ile):").pack()
    entry = tk.Entry(root)
    entry.pack()

    tk.Label(root, text="Sıralama Algoritmasi").pack()
    tk.Button(root, text="Bubble Sort", command=lambda: siralama_uygulama(bubble_sort)).pack()
    tk.Button(root, text="Selection Sort", command=lambda: siralama_uygulama(selection_sort)).pack()
    tk.Button(root, text="Insertion Sort", command=lambda: siralama_uygulama(insertion_sort)).pack()
    tk.Button(root, text="Merge Sort", command=lambda: siralama_uygulama(merge_sort)).pack()
    tk.Button(root, text="Heap Sort", command=lambda: siralama_uygulama(heap_sort)).pack()
    tk.Button(root, text="Radix Sort", command=lambda: siralama_uygulama(radix_sort)).pack()

    canvas = tk.Canvas(root, width=600, height=400, bg="white")
    canvas.pack()

    root.mainloop()

if __name__ == "__main__":
    siralamaya_basla()
