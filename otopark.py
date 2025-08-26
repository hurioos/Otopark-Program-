from tkinter import *

def ucret_hesapla():
    deger = entry_saat.get().strip()
    if not deger.isdigit():
        sonuc_var.set("Lütfen geçerli bir saat girin.")
        return

    saat = int(deger)
    if saat <= 1:
        ucret = 10
    elif saat <= 5:
        ucret = 8 * saat
    else:
        ucret = 6 * saat

    sonuc_var.set(f"Ödemeniz Gereken Ücret: {ucret} TL")

pencere = Tk()
pencere.title("Otopark Programı")
pencere.geometry("380x220")

# Açıklama
Label(pencere, text="Otoparkta kaldığınız saat (tam sayı):").grid(row=0, column=0, padx=16, pady=(16,6), sticky="w")

# Giriş kutusu ve buton
entry_saat = Entry(pencere, width=20)
entry_saat.grid(row=1, column=0, padx=16, pady=6, sticky="w")
Button(pencere, text="Hesapla", command=ucret_hesapla).grid(row=1, column=1, padx=8, pady=6)

# Sonuç etiketi
sonuc_var = StringVar(value="Ücret burada görünecek.")
Label(pencere, textvariable=sonuc_var, fg="blue").grid(row=2, column=0, columnspan=2, padx=16, pady=(10,16), sticky="w")

pencere.mainloop()
