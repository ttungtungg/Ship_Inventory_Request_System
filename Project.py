from unittest import case


class ShipInventorySystem:
    def __init__(self):
        self.requests = []
        
        self.users = {
            "admin": {"password": "111", "role": "admin"},
            "crew": {"password": "222", "role": "crew"}
        }
        self.current_user = None
        self.current_role = None

    def login(self):
        print("""
================================
   LOGIN - SHIP INVENTORY
================================
""")
        username = input("Username: ")
        password = input("Password: ")

        user = self.users.get(username)
        if user and user["password"] == password:
            self.current_user = username
            self.current_role = user["role"]
            print(f"\nLogin berhasil! Selamat datang, {username} ({self.current_role.upper()}).")
            return True
        else:
            print("\nUsername atau password salah!")
            return False

    def tambah_permintaan(self):
        nama_barang = input("Nama Barang: ")
        try:
            jumlah = int(input("Jumlah: "))
        except ValueError:
            print("\nJumlah harus berupa angka!")
            return

        data = {
            "id": len(self.requests) + 1,
            "barang": nama_barang,
            "jumlah": jumlah,
            "status": "Pending",
            "pengaju": self.current_user
        }

        self.requests.append(data)
        print("\nPermintaan berhasil ditambahkan!")

    def lihat_permintaan(self):
        if not self.requests:
            print("\nBelum ada data.")
            return

        print("\n===== DAFTAR PERMINTAAN =====")
        for item in self.requests:
            print(f"""
ID      : {item['id']}
Barang  : {item['barang']}
Jumlah  : {item['jumlah']}
Pengaju : {item['pengaju']}
Status  : {item['status']}
""")

    def approve_permintaan(self):
        try:
            id_request = int(input("Masukkan ID yang ingin diapprove: "))
        except ValueError:
            print("\nID harus berupa angka!")
            return

        for item in self.requests:
            if item["id"] == id_request:
                item["status"] = "Approved"
                print("Permintaan berhasil diapprove!")
                return

        print("ID tidak ditemukan!")

    def hapus_permintaan(self):
        try:
            id_request = int(input("Masukkan ID yang ingin dihapus: "))
        except ValueError:
            print("\nID harus berupa angka!")
            return

        for item in self.requests:
            if item["id"] == id_request:
                self.requests.remove(item)
                print("Permintaan berhasil dihapus!")
                return

        print("ID tidak ditemukan!")

    def menu_crew(self):
        while True:
            print("""
================================
SHIP INVENTORY SYSTEM (CREW)
================================
1. Buat Permintaan Barang
2. Logout
""")
            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                self.tambah_permintaan()
            elif pilihan == "2":
                print("Logout berhasil.")
                break
            else:
                print("Menu tidak tersedia!")

    def menu_admin(self):
        while True:
            print("""
================================
SHIP INVENTORY SYSTEM (ADMIN)
================================
1. Buat Permintaan Barang
2. Lihat Permintaan
3. Approve Permintaan
4. Hapus Permintaan
5. Logout
""")
            pilihan = input("Pilih menu: ")
            match pilihan:
                case "1":
                    self.tambah_permintaan()
                case "2":
                    self.lihat_permintaan()
                case "3":
                    self.approve_permintaan()
                case "4":
                    self.hapus_permintaan()
                case "5":
                    print("Logout berhasil.")
                    break
                case _:
                    print("Menu tidak tersedia!")

    def jalankan(self):
        while True:
            print("""
================================
SHIP INVENTORY REQUEST SYSTEM
================================
1. Login
2. Keluar Program
""")
            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                if self.login():
                    if self.current_role == "admin":
                        self.menu_admin()
                    elif self.current_role == "crew":
                        self.menu_crew()
            elif pilihan == "2":
                print("Terimakasih")
                break
            else:
                print("Menu tidak tersedia!")