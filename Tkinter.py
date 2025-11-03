import tkinter as tk

# Fungsi untuk menampilkan hasil prediksi
def tampilkan_hasil(): # fungsi untuk menampilkan hasil prediksi
    hasil_label.config(text="Prodi Pilihan: Teknologi Informasi") # menampilkan hasil prediksi pada label

# Membuat jendela utama
root = tk.Tk() # membuat jendela utama
root.title("Aplikasi Prediksi Prodi Pilihan") # judul jendela
root.geometry("400x500") # ukuran jendela

# - 1 label judul Aplikasi prediksi Prodi Pilihan
judul_label = tk.Label(root, text="Aplikasi Prediksi Prodi Pilihan", font=("Arial", 14, "bold")) # membuat label
judul_label.pack(pady=10) # menempatkan label di jendela

# Frame untuk input nilai
frame_nilai = tk.Frame(root) # membuat frame untuk input nilai
frame_nilai.pack(pady=10) # menempatkan frame di jendela

# 2 Membuat 10 input nilai mata pelajaran
entri_nilai = [] # list untuk menyimpan entri nilai
for i in range(10): # loop untuk membuat 10 input nilai
    label = tk.Label(frame_nilai, text=f"Nilai Mata Pelajaran {i+1}:") # membuat label untuk setiap input nilai
    label.grid(row=i, column=0, sticky="w", padx=5, pady=5) # menempatkan label di grid
    entry = tk.Entry(frame_nilai) # membuat entry untuk input nilai
    entry.grid(row=i, column=1, padx=5, pady=5) # menempatkan entry di grid
    entri_nilai.append(entry) # menambahkan entry ke list

# 1 button bertuliskan Hasil Prediksi
prediksi_button = tk.Button(root, text="Hasil Prediksi", command=tampilkan_hasil) # membuat tombol untuk menampilkan hasil prediksi
prediksi_button.pack(pady=20) # menempatkan tombol di jendela

# 1 label luaran hasil produksi
hasil_label = tk.Label(root, text="", font=("Arial", 12)) # membuat label untuk menampilkan hasil prediksi
hasil_label.pack(pady=10) # menempatkan label di jendela

# Menjalankan aplikasi
root.mainloop() # menjalankan loop utama tkinter