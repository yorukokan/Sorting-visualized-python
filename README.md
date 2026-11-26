<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F172A,50:0EA5E9,100:10B981&height=210&section=header&text=Sorting%20Visualized%20Python&fontSize=42&fontColor=F8FAFC&fontAlignY=38&desc=Tkinter%20Sorting%20Algorithm%20Visualizer%20%E2%80%A2%20S%C4%B1ralama%20Algoritmalar%C4%B1%20G%C3%B6rselle%C5%9Ftiricisi&descSize=16&descAlignY=62&animation=fadeIn" width="100%" alt="Sorting Visualized Python Header" />

<a href="https://github.com/yorukokan/sorting-visualized-python">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=18&duration=2600&pause=900&color=34D399&center=true&vCenter=true&width=780&lines=6+Sorting+Algorithms+%E2%80%A2+Bubble%2C+Selection%2C+Insertion%2C+Merge%2C+Heap%2C+Radix;Real-Time+Tkinter+Canvas+Bar+Animation+%28600x400%29;Ad%C4%B1m+Ad%C4%B1m+Kar%C5%9F%C4%B1la%C5%9Ft%C4%B1rma+ve+Renk+Kodlu+%C3%87ubuk+G%C3%B6rselle%C5%9Ftirme;Zero+External+Dependencies+%E2%80%A2+Pure+Python+Standard+Library" alt="Typing Animation" />
</a>

<br/>

<a href="https://www.python.org/">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&labelColor=0B0F19&logo=python&logoColor=white" alt="Python 3.x" />
</a>
<a href="https://github.com/yorukokan">
  <img src="https://img.shields.io/badge/GitHub-yorukokan-181717?style=for-the-badge&labelColor=0B0F19&logo=github&logoColor=white" alt="GitHub" />
</a>
<a href="https://linkedin.com/in/okanyoruk">
  <img src="https://img.shields.io/badge/LinkedIn-okanyoruk-0A66C2?style=for-the-badge&labelColor=0B0F19&logo=linkedin&logoColor=white" alt="LinkedIn" />
</a>
<a href="mailto:okanyoruk.tr@gmail.com">
  <img src="https://img.shields.io/badge/Email-okanyoruk.tr%40gmail.com-EA4335?style=for-the-badge&labelColor=0B0F19&logo=gmail&logoColor=white" alt="Email" />
</a>

</div>

---

## 🎯 Overview · Proje Özeti

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🇬🇧 English</h3>
      <p>
        <b>Sorting Visualized Python</b> is a single-file desktop application built with Python's standard library (<code>tkinter</code>, <code>random</code>, <code>time</code>) to animate how classic sorting algorithms operate step by step.
      </p>
      <ul>
        <li>Implements <b>6 sorting algorithms</b> (<code>bubble_sort</code>, <code>selection_sort</code>, <code>insertion_sort</code>, <code>merge_sort</code>, <code>heap_sort</code>, <code>radix_sort</code>) along with helper routines (<code>heapify</code>, <code>counting_sort</code>).</li>
        <li>Records array snapshots (<code>adımlar</code>) and compared index pairs (<code>karsilastirilanlar</code>) before replaying them on a <code>600x400</code> <code>tk.Canvas</code>.</li>
        <li>Supports custom space-separated integer input via <code>tk.Entry</code> as well as automatic generation of 10 random integers in the <code>[10, 100]</code> range.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🇹🇷 Türkçe</h3>
      <p>
        <b>Sorting Visualized Python</b>, klasik sıralama algoritmalarının adım adım nasıl çalıştığını canlandırmak amacıyla yalnızca Python standart kütüphanesi (<code>tkinter</code>, <code>random</code>, <code>time</code>) kullanılarak geliştirilmiş tek dosyalı bir masaüstü uygulamasıdır.
      </p>
      <ul>
        <li><b>6 sıralama algoritmasını</b> (<code>bubble_sort</code>, <code>selection_sort</code>, <code>insertion_sort</code>, <code>merge_sort</code>, <code>heap_sort</code>, <code>radix_sort</code>) ve yardımcı fonksiyonları (<code>heapify</code>, <code>counting_sort</code>) içerir.</li>
        <li>Algoritma çalışırken dizi kopyalarını (<code>adımlar</code>) ve karşılaştırılan indeks çiftlerini (<code>karsilastirilanlar</code>) kaydedip <code>600x400</code> boyutundaki <code>tk.Canvas</code> üzerinde oynatır.</li>
        <li><code>tk.Entry</code> üzerinden boşlukla ayrılmış sayı girişini veya <code>[10, 100]</code> aralığında 10 rastgele tam sayı üretimini destekler.</li>
      </ul>
    </td>
  </tr>
</table>

---

## ✨ Key Features · Öne Çıkan Özellikler

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>🔢 6 Sorting Algorithms · 6 Sıralama Algoritması</h4>
      <b>EN:</b> Provides dedicated functions and GUI buttons for Bubble, Selection, Insertion, Merge, Heap (with <code>heapify</code>), and Radix Sort (with <code>counting_sort</code>).<br/>
      <b>TR:</b> Bubble, Selection, Insertion, Merge, Heap (<code>heapify</code> ile) ve Radix Sort (<code>counting_sort</code> ile) için ayrı fonksiyonlar ve arayüz butonları sunar.<br/><br/>
      <code>SortAlgorithms.py</code> · <code>bubble_sort</code> · <code>selection_sort</code> · <code>insertion_sort</code> · <code>merge_sort</code> · <code>heap_sort</code> · <code>radix_sort</code>
    </td>
    <td width="50%" valign="top">
      <h4>📊 Step-by-Step Canvas Replay · Adım Adım Canvas Oynatımı</h4>
      <b>EN:</b> Captures each intermediate array state in <code>adımlar</code> and renders proportional rectangular bars with numeric value labels at <code>0.2s</code> intervals.<br/>
      <b>TR:</b> Her ara dizi durumunu <code>adımlar</code> listesinde saklar ve değer etiketli dikey çubukları <code>0.2</code> saniye aralıklarla yeniden çizer.<br/><br/>
      <code>SortAlgorithms.py</code> · <code>sutun_ciz</code> · <code>siralamayi_gorsellestir</code> · <code>time.sleep(0.2)</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🎨 Color-Coded Bar States · Renk Kodlu Çubuk Durumları</h4>
      <b>EN:</b> Highlights actively compared indices in <code>red</code>, processed/sorted indices up to <code>sorted_index</code> in <code>green</code>, and remaining elements in <code>blue</code>.<br/>
      <b>TR:</b> O an karşılaştırılan indeksleri <code>red</code> (kırmızı), <code>sorted_index</code> sınırına kadar sıralananları <code>green</code> (yeşil) ve diğerlerini <code>blue</code> (mavi) renkte gösterir.<br/><br/>
      <code>SortAlgorithms.py</code> · <code>sutun_ciz</code> · <code>karsilastirilanlar</code>
    </td>
    <td width="50%" valign="top">
      <h4>🎛️ Interactive Tkinter UI · Etkileşimli Tkinter Arayüzü</h4>
      <b>EN:</b> Offers a <code>tk.OptionMenu</code> data-source selector, a space-separated <code>tk.Entry</code> field, and one-click buttons inside the <code>"Sıralama Algoritmasi"</code> window.<br/>
      <b>TR:</b> <code>"Sıralama Algoritmasi"</code> penceresi içinde <code>tk.OptionMenu</code> veri seçici, boşluklu <code>tk.Entry</code> giriş alanı ve tek tıkla başlatma butonları sunar.<br/><br/>
      <code>SortAlgorithms.py</code> · <code>siralamaya_basla</code> · <code>siralama_uygulama</code>
    </td>
  </tr>
</table>

<details>
<summary><b>📋 Implemented Algorithms Reference · Uygulanan Algoritmalar Referansı</b></summary>

| Algorithm / Algoritma | Function / Fonksiyon | Helper / Yardımcı | Order in Code / Koddaki Sıralama Yönü | Source / Kaynak |
| :--- | :--- | :--- | :--- | :--- |
| Bubble Sort | `bubble_sort` | — | Descending (`dizi[j] < dizi[j + 1]`) | [`SortAlgorithms.py`](SortAlgorithms.py#L8-L17) |
| Selection Sort | `selection_sort` | — | Descending (`dizi[j] > dizi[max_idx]`) | [`SortAlgorithms.py`](SortAlgorithms.py#L19-L30) |
| Insertion Sort | `insertion_sort` | — | Descending (`key > dizi[j]`) | [`SortAlgorithms.py`](SortAlgorithms.py#L32-L43) |
| Merge Sort | `merge_sort` | `merge` (nested) | Descending (`left[i] > right[j]`) | [`SortAlgorithms.py`](SortAlgorithms.py#L45-L68) |
| Heap Sort | `heap_sort` | `heapify` | Ascending (max-heap extraction) | [`SortAlgorithms.py`](SortAlgorithms.py#L70-L98) |
| Radix Sort | `radix_sort` | `counting_sort` | Ascending (base-10 LSD) | [`SortAlgorithms.py`](SortAlgorithms.py#L100-L129) |

</details>

---

## 🏗️ Architecture · Mimari

```text
+-------------------------------------------------------------------------+
|                    siralamaya_basla()  [tk.Tk GUI]                      |
|  * Title: "Sıralama Algoritmasi"                                        |
|  * Data selector: tk.OptionMenu + tk.Entry ("10 sayı girin...")         |
|  * 6 Algorithm tk.Buttons -> siralama_uygulama(sort_function)           |
+------------------------------------+------------------------------------+
                                     |
                                     v
+-------------------------------------------------------------------------+
|                  siralama_uygulama(sort_function)                       |
|  * Reads space-separated ints OR generates 10 ints via random.randint   |
|  * Initializes snapshots (adımlar = []) & pairs (karsilastirilanlar=[]) |
|  * Runs sort_function(dizi.copy(), adımlar, karsilastirilanlar)         |
+------------------------------------+------------------------------------+
                                     |
          +--------------------------+--------------------------+
          v                                                     v
+-----------------------------+               +-----------------------------+
|   Sorting Algorithms        |               | siralamayi_gorsellestir()   |
|   * bubble_sort             |               |  * Iterates adımlar list    |
|   * selection_sort          |               |  * Tracks sorted_index      |
|   * insertion_sort          | ------------> |  * Calls sutun_ciz()        |
|   * merge_sort              |               |  * time.sleep(0.2)          |
|   * heap_sort (+ heapify)   |               |  * canvas.update()          |
|   * radix_sort              |               +--------------+--------------+
|     (+ counting_sort)       |                              |
+-----------------------------+                              v
                                              +-----------------------------+
                                              |   sutun_ciz() [tk.Canvas]   |
                                              |  * 600x400 white canvas     |
                                              |  * Red: compared pair       |
                                              |  * Green: <= sorted_index  |
                                              |  * Blue: remaining bars     |
                                              +-----------------------------+
```

---

## 🛠️ Tech Stack · Teknoloji Yığını

<div align="center">

<img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&labelColor=0D1117&logo=python&logoColor=white" alt="Python" />
<img src="https://img.shields.io/badge/Tkinter-tk.Canvas%20GUI-0EA5E9?style=for-the-badge&labelColor=0D1117&logo=python&logoColor=white" alt="Tkinter" />
<img src="https://img.shields.io/badge/random-StdLib-10B981?style=for-the-badge&labelColor=0D1117" alt="random" />
<img src="https://img.shields.io/badge/time-StdLib-34D399?style=for-the-badge&labelColor=0D1117" alt="time" />

</div>

| Component / Bileşen | Role in Code / Koddaki Rolü | Source / Kaynak |
| :--- | :--- | :--- |
| `Python 3` | Core runtime for all sorting routines and GUI execution / Tüm sıralama rutinleri ve arayüz için çalışma zamanı | [`SortAlgorithms.py`](SortAlgorithms.py) |
| `tkinter` (`tk`) | Desktop window (`tk.Tk`), controls (`Label`, `OptionMenu`, `Entry`, `Button`), and `600x400` bar chart (`tk.Canvas`) | [`SortAlgorithms.py`](SortAlgorithms.py#L1) |
| `random` | Generates 10 random integers between `10` and `100` (`random.randint(10, 100)`) | [`SortAlgorithms.py`](SortAlgorithms.py#L2) |
| `time` | Controls animation pacing with `time.sleep(0.2)` between canvas frame updates | [`SortAlgorithms.py`](SortAlgorithms.py#L3) |

---

## 📂 Project Structure · Proje Yapısı

```text
sorting-visualized-python/
├── .gitattributes       # LF line-ending normalization (* text=auto)
├── .gitignore           # Standard Python cache & build ignore rules
├── README.md            # Bilingual project documentation (EN · TR)
└── SortAlgorithms.py    # All 6 sorting algorithms, animation loop, and Tkinter GUI
```

---

## 🚀 Getting Started · Kurulum ve Çalıştırma

### 1. Prerequisites · Gereksinimler

- **Python 3.x** with **Tkinter** support (`tkinter` is part of the Python standard library; on some Linux distributions you may need `sudo apt install python3-tk`).
- No third-party `pip` packages are required.

### 2. Clone & Run · Klonlama ve Çalıştırma

```bash
git clone https://github.com/yorukokan/sorting-visualized-python.git
cd sorting-visualized-python
python3 SortAlgorithms.py
```

### 3. Usage · Kullanım

1. Launch `SortAlgorithms.py` to open the **"Sıralama Algoritmasi"** Tkinter window.
2. Choose an input mode from the dropdown menu (default generates 10 random integers in `[10, 100]` unless `"Kullanıcı Sayı Girişi"` is matched, or enter space-separated integers in the text field).
3. Click any algorithm button (**Bubble Sort**, **Selection Sort**, **Insertion Sort**, **Merge Sort**, **Heap Sort**, or **Radix Sort**) to watch the animated bar chart on the canvas.

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F172A,50:0EA5E9,100:10B981&height=100&section=footer" width="100%" alt="Sorting Visualized Python Footer" />

<sub>⚡ <b>Okan Yörük</b> · Sorting Visualized Python · <a href="https://github.com/yorukokan">github.com/yorukokan</a></sub>

</div>
