# %% ==================  BANK CUSTOMER DATA PROFILE ==================
# Konsep: variables & data types, input/casting, string ops,
# if/elif/else, while/for, break/continue, list/tuple/dict/set,
# functions (default parameter, calling other functions), map & filter.

# %% ---------- CUSTOMERS DATA ----------
customers = {
    "C001": {"customer_id":"C001","full_name":"Afi Pratama","dob":"1995-03-12","phone":"081234567890","email":"afi.pratama@mail.com","account_type":"Tabungan","balance":15000000.0,"is_active":True},
    "C002": {"customer_id":"C002","full_name":"Sari Lestari","dob":"1996-11-02","phone":"089876543210","email":"sari.lestari@mail.com","account_type":"Giro","balance":7200000.0,"is_active":True},
    "C003": {"customer_id":"C003","full_name":"Rizky Hidayat","dob":"1989-07-19","phone":"081122334455","email":"rizky.hidayat@mail.com","account_type":"Deposito","balance":350000000.0,"is_active":True},
    "C004": {"customer_id":"C004","full_name":"Nadia Kusuma","dob":"1992-02-25","phone":"082145678901","email":"nadia.kusuma@mail.com","account_type":"Tabungan","balance":25000000.0,"is_active":True},
    "C005": {"customer_id":"C005","full_name":"Budi Santoso","dob":"1985-05-15","phone":"087712345678","email":"budi.santoso@mail.com","account_type":"Giro","balance":55000000.0,"is_active":True},
    "C006": {"customer_id":"C006","full_name":"Tania Rahmawati","dob":"1998-01-21","phone":"081345678912","email":"tania.rahma@mail.com","account_type":"Tabungan","balance":8700000.0,"is_active":True},
    "C007": {"customer_id":"C007","full_name":"Dian Permana","dob":"1991-09-09","phone":"085612345679","email":"dian.permana@mail.com","account_type":"Deposito","balance":220000000.0,"is_active":False},
    "C008": {"customer_id":"C008","full_name":"Linda Wijaya","dob":"1994-06-03","phone":"081298765432","email":"linda.wijaya@mail.com","account_type":"Tabungan","balance":9800000.0,"is_active":True},
    "C009": {"customer_id":"C009","full_name":"Agus Saputra","dob":"1990-08-17","phone":"082234567890","email":"agus.saputra@mail.com","account_type":"Giro","balance":31000000.0,"is_active":True},
    "C010": {"customer_id":"C010","full_name":"Fitri Handayani","dob":"1997-12-28","phone":"085233445566","email":"fitri.handayani@mail.com","account_type":"Tabungan","balance":12500000.0,"is_active":True}
}

ACCOUNT_TYPES = ("Tabungan", "Giro", "Deposito")
MENU_ITEMS = (
    "Read Data",
    "Create Data",
    "Update Data",
    "Delete",
    "Summary",
    "Exit"
)

# %% ---------- UTIL ----------
def pause():
    input("\n(Enter untuk lanjut) ")

def id_exists(cid):
    return cid in customers

def non_empty(s):
    return len(s.strip()) > 0

def to_float_or_none(text):
    if text.strip() == "":
        return None
    try:
        return float(text)
    except ValueError:
        return None

def input_yes_no(prompt):
    ans = input(prompt).strip().lower()
    if ans in ("y", "n"):
        return ans
    print("Jawab 'y' atau 'n'.")
    return input_yes_no(prompt)

def input_with_check(prompt, checker, err_msg):
    val = input(prompt)
    if checker(val):
        return val
    print(err_msg)
    return input_with_check(prompt, checker, err_msg)

# %% ---------- VIEW ----------
def show_one(c):
    status = "Active" if c["is_active"] else "Inactive"
    print(f'{c["customer_id"]:4} | {c["full_name"]:18} | {c["account_type"]:8} | '
          f'{c["phone"]:13} | {c["email"]:22} | {c["balance"]:12,.0f} | {status}')

def show_table(limit=100):
    print("\nID   | Nama               | Tipe     | Phone         | Email                  | Saldo         | Status")
    print("-"*110)
    count = 0
    for c in customers.values():
        if count >= limit:
            break
        show_one(c)
        count += 1

# %% ---------- CRUD ----------
def create_customer():
    print("\n=== CREATE CUSTOMER ===")
    cid = input_with_check("Customer ID (mis. C011): ",
                           lambda s: non_empty(s) and (not id_exists(s)),
                           "ID kosong/duplikat.")
    name = input_with_check("Nama lengkap: ", non_empty, "Tidak boleh kosong.")
    dob  = input_with_check("Tanggal lahir (YYYY-MM-DD): ", non_empty, "Tidak boleh kosong.")
    phone= input_with_check("No HP (mulai 08): ", non_empty, "Tidak boleh kosong.")
    email= input_with_check("Email: ", non_empty, "Tidak boleh kosong.")

    print("Tipe akun:", ", ".join(ACCOUNT_TYPES))
    acc = input_with_check("Pilih tipe akun: ",
                           lambda s: s.title() in ACCOUNT_TYPES,
                           "Harus Tabungan/Giro/Deposito.").title()

    bal_text = input_with_check("Saldo awal: ",
                                lambda t: (to_float_or_none(t) is not None) and (to_float_or_none(t) >= 0),
                                "Saldo harus angka >= 0.")
    bal = float(bal_text)

    customers[cid] = {
        "customer_id": cid.strip(),
        "full_name": name.strip(),
        "dob": dob.strip(),
        "phone": phone.strip(),
        "email": email.strip(),
        "account_type": acc,
        "balance": bal,
        "is_active": True
    }
    print(f"Customer {cid} ditambahkan.")

def read_menu():
    while True:
        print("\n=== READ MENU ===")
        print("1) Lihat semua data nasabah")
        print("2) Cari data nasabah (by ID / Nama)")
        print("3) Urutkan berdasarkan saldo")
        print("4) Kembali")
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            show_table()

        elif pilih == "2":
            q = input("Masukkan ID atau sebagian nama: ").strip().lower()
            hasil = [c for c in customers.values() 
                     if q in c["customer_id"].lower() or q in c["full_name"].lower()]
            if hasil:
                print("\nHasil pencarian:"); print("-"*110)
                for c in hasil:
                    show_one(c)
            else:
                print("Data tidak ditemukan.")

        elif pilih == "3":
            items = sorted(customers.values(), key=lambda c: c["balance"], reverse=True)
            print("\nData diurutkan berdasarkan saldo terbesar:"); print("-"*110)
            for c in items:
                show_one(c)

        elif pilih == "4":
            break
        else:
            print("Pilihan tidak valid.")
        pause()

def update_customer():
    print("\n=== UPDATE CUSTOMER ===")
    cid = input("Customer ID: ").strip()
    if not id_exists(cid):
        print("ID tidak ditemukan."); return
    c = customers[cid]
    print("Field: phone, email, balance, account_type, is_active")
    field = input("Pilih field: ").strip().lower()

    if field == "phone":
        val = input_with_check("No HP baru: ", non_empty, "Tidak boleh kosong.")
        c["phone"] = val.strip(); print("Phone diperbarui.")
    elif field == "email":
        val = input_with_check("Email baru: ", non_empty, "Tidak boleh kosong.")
        c["email"] = val.strip(); print("Email diperbarui.")
    elif field == "balance":
        txt = input_with_check("Saldo baru: ",
                               lambda t: (to_float_or_none(t) is not None) and (to_float_or_none(t) >= 0),
                               "Harus angka >= 0.")
        c["balance"] = float(txt); print("Saldo diperbarui.")
    elif field == "account_type":
        print("Tipe akun:", ", ".join(ACCOUNT_TYPES))
        val = input_with_check("Tipe akun baru: ",
                               lambda s: s.title() in ACCOUNT_TYPES,
                               "Harus Tabungan/Giro/Deposito.").title()
        c["account_type"] = val; print("Tipe akun diperbarui.")
    elif field == "is_active":
        yn = input_yes_no("Aktif? (y/n): ")
        c["is_active"] = (yn == "y"); print("Status aktif diperbarui.")
    else:
        print("Field tidak dikenali.")

def delete_customer():
    print("\n=== DELETE MENU ===")
    cid = input("Customer ID: ").strip()
    if not id_exists(cid):
        print("ID tidak ditemukan."); pause(); return

    print("1) Soft delete (set is_active=False)")
    print("2) Hard delete (hapus dari database)")
    pilih = input("Pilih: ").strip()

    if pilih == "1":
        customers[cid]["is_active"] = False
        print("Soft delete berhasil.")
    elif pilih == "2":
        customers.pop(cid)
        print("Hard delete berhasil (data dihapus dari collection).")
    else:
        print("Pilihan tidak valid.")
    pause()

# %% ---------- SUMMARY ----------
def summary():
    print("\n=== SUMMARY ===")
    aktif = list(filter(lambda c: c["is_active"], customers.values()))
    total_aktif = len(aktif)
    saldo_aktif = list(map(lambda c: c["balance"], aktif))
    total_saldo = sum(saldo_aktif) if total_aktif > 0 else 0.0
    rata2 = (total_saldo / total_aktif) if total_aktif > 0 else 0.0

    tipe_unik = set(map(lambda c: c["account_type"], customers.values()))

    print(f"Nasabah aktif   : {total_aktif}")
    print(f"Total saldo     : {total_saldo:,.0f}")
    print(f"Rata-rata saldo : {rata2:,.0f}")
    print(f"Tipe akun unik  : {', '.join(sorted(tipe_unik))}")

    # TOP-3 saldo terbesar (bubble-sort mini)
    items = list(aktif)
    for i in range(len(items)):
        swapped = False
        for j in range(0, len(items)-i-1):
            if items[j]["balance"] < items[j+1]["balance"]:
                items[j], items[j+1] = items[j+1], items[j]
                swapped = True
        if not swapped: break
    print("\nTOP 3 Saldo Terbesar:")
    for k in range(min(3, len(items))):
        c = items[k]
        print(f'{k+1}. {c["customer_id"]} - {c["full_name"]} : {c["balance"]:,.0f}')

# %% ---------- MENU UTAMA ----------
def main_menu():
    while True:
        print("\n===== BANK CUSTOMER DATA PROFILE =====")
        for i, item in enumerate(MENU_ITEMS, start=1):
            print(f"{i}. {item}")
        pilih = input("Pilih menu: ").strip()

        if pilih == "1":
            read_menu()
        elif pilih == "2":
            create_customer()
        elif pilih == "3":
            update_customer()
        elif pilih == "4":
            delete_customer()
        elif pilih == "5":
            summary(); pause()
        elif pilih == "6":
            print("Bye."); break
        else:
            print("Pilihan tidak valid."); continue

# %% ---------- RUN ----------
if __name__ == "__main__":
    main_menu()