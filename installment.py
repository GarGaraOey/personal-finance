#Installment



def minta_harga():
  while True:
    try:
      harga = int(input("Masukkan Harga Barang : "))
      if harga <= 0:
        print("Harga Barang Tidak Wajar (Bukan Positif)!")
        continue
      else:
        return harga
    except ValueError:
      print("Harga Tidak diketahui")
      continue 

def minta_pokok(harga):
  while True:
    try:
      uang_muka = int(input("Masukkan Uang Muka : "))
      if uang_muka < 0:
        print("Uang Muka Tidak Wajar (Negatif)")
        continue 
      elif uang_muka > harga:
        print("Uang Muka Melebihi Harga!")
        continue
      else:
        pokok = harga - uang_muka
        return pokok
    except ValueError:
      print("Uang Muka Tidak Diketahui")
      continue 
      
def minta_tenor():
  while True:
    satuan_tenor = input("Pilih Jangka Dalam (M/Y) : ").upper()
    if satuan_tenor not in ["M","Y"]:
      print("Unit Tidak diketahui")
      continue
    try:
      tenor = int(input("Jangka Waktu (Tenor) : "))

      if tenor <= 0:
        print("Tenor Tidak Wajar!")
        continue
      else:
        if satuan_tenor == "M":
          return tenor
        elif satuan_tenor == "Y":
          return tenor * 12
        else:
          print("Unit Tidak dikenal!")
          continue
    except ValueError:
      print("Tenor Tidak Diketahui")
      continue

def minta_bunga():
  while True:
    pilihan_jenis = input("Jenis Bunga : \n1. Flat \n2. Effective \n| ")
    match pilihan_jenis:
      case "1":
        jenis_bunga = "F"
      case "2":
        jenis_bunga = "E"
      case _:
        print("Jenis Tidak Diketahui")
        continue
    break
  
  while True:
    pilihan_satuan = input("Satuan Bunga : \n1. Bulan \n2. Tahun \n| ")
    match pilihan_satuan:
      case "1":
        satuan_bunga = "M"
      case "2":
        satuan_bunga = "Y"
      case _:
        print("Satuan Tidak Diketahui")
        continue
    break

  while True:
    try:
      bunga = float(input("Suku Bunga : "))
      if bunga < 0:
        print("Suku Bunga Tidak Wajar!")
        continue
      elif bunga >= 100:
        print("Suku Bunga Melebihi Batas")
        continue
      else:
        break
    except ValueError:
      print("Bunga Tidak Diketahu")
      continue
  return {"bunga": bunga, "jenis": jenis_bunga, "satuan": satuan_bunga}


def hitung_cicilan(pokok, tenor, data_bunga):
  if pokok == 0:
    return {"angsuran": 0, "total_bunga": 0, "total_bayar": 0, "lunas": True}
  else:
    bunga = data_bunga["bunga"]
    jenis_bunga = data_bunga["jenis"]
    satuan_bunga = data_bunga["satuan"]
    if satuan_bunga == "M":
      bunga *= 12

    if bunga == 0:
      angsuran = pokok / tenor
      total_bunga = 0

    elif jenis_bunga == "F":
      total_bunga = pokok * (bunga / 100) * (tenor / 12)
      angsuran = (pokok + total_bunga) / tenor
      
    else:
      bunga_bulanan = bunga / 100 / 12
      angsuran = pokok * bunga_bulanan / (1 - (1 + bunga_bulanan) ** -tenor)
      total_bunga = angsuran * tenor - pokok

    total_bayar = pokok + total_bunga
    return {"angsuran": angsuran, "total_bunga": total_bunga, "total_bayar": total_bayar, "lunas": False}

