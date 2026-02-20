
# Program Kasir Sederhana

# Input data pembeli
nama = input("Masukkan nama pembeli: ")
total_belanja = float(input("Masukkan total belanja: "))
status_member = input("Apakah pembeli member? (ya/tidak): ").lower()

# Proses perhitungan
if status_member == "ya":
    diskon = 0.4 * total_belanja
    total_bayar = total_belanja - diskon
else:
    total_bayar = total_belanja

# Output hasil
print("\n===== STRUK PEMBELIAN =====")
print("Nama Pembeli :", nama)
print("Total Belanja :", total_belanja)

if status_member == "ya":
    print("Status        : Member (Diskon 40%)")
else:
    print("Status        : Bukan Member")

print("Total Bayar   :", total_bayar)