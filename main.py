import os
import installment as inst


def main():
  harga = inst.minta_harga()
  pokok = inst.minta_pokok(harga)

  tenor = inst.minta_tenor()
  data_bunga = inst.minta_bunga()

  hasil = inst.hitung_cicilan(pokok, tenor, data_bunga)

  if hasil["lunas"]:
    print("Angsuran Lunas")
  else:
    print(f"Angsuran : {hasil['angsuran']} \nTotal Bunga : {hasil['total_bunga']} \nTotal Biaya : {hasil['total_bayar']}")

if __name__ == "__main__":
  main()
