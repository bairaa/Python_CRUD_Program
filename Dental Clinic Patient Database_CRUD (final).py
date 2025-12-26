

## NOTES ##
# Dental Clinic Patient Database
# a simple CRUD program
# User(s) : doctors and admins (a higher authority on doctors)




from tabulate import tabulate
from datetime import datetime
from datetime import date


patient_database = {
    'DGNAYP1' : {'name':'Ayu Lestari Kamma',
    'sex':'P',
    'birthdate':'03-12-1998',
    'city':'Tangerang', 
    'phone':'081200019823', 
    'diagnosis':'pulpitis reversible gigi 1.4', 
    'treatment':'penambalan permanen gigi 1.4'},

    'DGNRAL2' : {'name':'Rangga Putra',
    'sex':'L', 
    'birthdate':'05-07-1996',
    'city':'Bandung',
    'phone':'082100057396',
    'diagnosis':'pulpitis akut gigi 3.6',
    'treatment':'perawatan syaraf gigi 3.6'},

    'DGNMAL3' : {'name':'Made Arta', 
    'sex':'L',
    'birthdate':'21-01-1985',
    'city':'Depok',
    'phone':'081300002000',
    'diagnosis':'abses gingival e.c gangraen pulpae gigi 4.5',
    'treatment':'penambalan sementara gigi 4.5'},

    'DGNMIP4' : {'name':'Mira Siregar',
    'sex':'P',
    'birthdate':'09-10-1997',
    'city':'Medan',
    'phone':'085200091097',
    'diagnosis':'gingivitis marginalis kronis generalisata',
    'treatment':'scaling seluruh gigi'},

    'DGNYAP5' : {'name':'Yani Kamma',
    'sex':'P',
    'birthdate':'30-04-1980',
    'city':'Jakarta',
    'phone':'081900300499',
    'diagnosis':'gangraen radix gigi 4.7',
    'treatment':'ekstraksi gigi 4.7'},

    'DGNANL6' : {'name':'Andi Nugroho',
    'sex':'L',
    'birthdate':'17-08-1993',
    'city':'Bogor',
    'phone':'081256789001',
    'diagnosis':'***menunggu diagnosis dari dokter',
    'treatment':'***menunggu tindakan dari dokter'},

    'DGNFIP7' : {'name':'Fina Putri',
    'sex':'P',
    'birthdate':'22-12-2002',
    'city':'Cikarang',
    'phone':'082278900654',
    'diagnosis':'pulpitis kronis gigi 2.5',
    'treatment':'***menunggu tindakan dari dokter'},

    'DGNRIL8' : {'name':'Rizky Ilham',
    'sex':'L',
    'birthdate':'01-04-1998',
    'city':'Bogor',
    'phone':'081389760432',
    'diagnosis':'abses periapikal gigi 1.6',
    'treatment':'perawatan saluran akar gigi 1.6'}
}

dentist_database = {
    "pass01":"drg. Nova Susilawati",
    "pass02":"drg. Alwi Bara",
    "pass03":"drg. Arini Vionita"
}

last_id = 8


def MainMenu():
    while True:
        width = 60
        print("\n")
        enter = input(f'''
            {"KLINIK drg. NOVA".center(width)}
            {"Selamat Datang di Basis Data Pasien!".center(width)}

            {("~"*25).center(width)}
            {"Halaman Utama".center(width)}
            {("~"*25).center(width)}
            1. Menampilkan Data Pasien
            2. Menambahkan Data Pasien
            3. Mengubah Data Pasien
            4. Menghapus Data Pasien
            5. Keluar dari Basis Data Pasien Klinik drg. Nova\n
            Masukkan nomor halaman yang ingin dituju: ''')

        if enter == '1': ## Read Menu
            SubMenu1()      

        elif enter == '2': ## Create Menu
            SubMenu2()

        elif enter == '3': ## Update Menu
            SubMenu3()              

        elif enter == '4': ## Delete Menu
            SubMenu4()

        elif enter == '5':
            print("\n")
            print(("-"*60).center(width))                
            print("KLINIK drg. NOVA".center(width))
            print(("~"*26).center(width))
            print("\n")
            print("Anda telah keluar dari Basis Data Pasien.".center(width))
            print("Sampai jumpa lagi!!".center(width))
            print(("-"*60).center(width))      
            print("\n")          
            break    

        else:
            print("\nMohon maaf, nomor halaman yang Anda masukkan tidak valid!")




## CRUD MENU ##

# READ MENU : display data by categories
def SubMenu1():
    while True:
        width = 60
        print("\n")
        enter = input(f'''
            {"Menampilkan Data Pasien".center(width)}
            {("~"*35).center(width)}                      
            1. Data Lengkap Pasien
            2. Tampilkan Usia pasien
            3. Cari Data Pasien Berdasarkan ID
            4. Cari Data Pasien Berdasarkan Nama
            5. Cari Data Pasien Berdasarkan Jenis Kelamin
            6. Cari Data Pasien Berdasarkan Kota
            7. Cari Data Pasien Berdasarkan Diagnosis
            8. Cari Data Pasien Berdasarkan Tindakan
            9. Cari Data Pasien Berdasarkan Diagnosis dan Tindakan yang kosong
            0. Kembali ke Halaman Utama\n
            Masukkan nomor halaman yang ingin dituju: ''')
        if enter == '1':
            if len(patient_database) != 0:
                ShowDatabase()
            else:
                print("\nMohon maaf, data yang Anda cari tidak ditemukan!")
        elif enter == '2':
            DisplayAge()
        elif enter == '3':
            FindID()
        elif enter == '4':
            FindName()
        elif enter == '5':
            FindS()
        elif enter == '6':
            FindCity()
        elif enter == '7':
            FindDgn()
        elif enter == '8':
            FindTrt()
        elif enter == '9':
            FindEmpty()
        elif enter == '0':
            break
        else:
            print("\nMohon maaf, nomor halaman yang Anda masukkan tidak valid!")


# CREATE MENU : add new data
def SubMenu2():
    while True:
        width = 60
        print("\n")
        enter = input(f'''
            {"Menambahkan Data Pasien".center(width)}
            {("~"*35).center(width)}
            1. Tambahkan Data Pasien
            2. Kembali ke Halaman Utama\n
            Masukkan nomor halaman yang ingin dituju: ''')
        if enter == '1':
            AddNewData()
        elif enter == '2':
            break
        else:
            print("\nMohon maaf, nomor halaman yang Anda masukkan tidak valid!")


# UPDATE MENU : update/change data
def SubMenu3():
    while True:
        width = 60
        print("\n")
        enter = input(f'''
            {"Mengubah Data Pasien".center(width)}
            {("~"*32).center(width)}
            1. Ubah Data Pasien (sebagai admin)
            2. Ubah Data Pasien (sebagai dokter)
            3. Kembali ke Halaman Utama\n
            Masukkan nomor halaman yang ingin dituju: ''')
        if enter == '1':
            UpdateForAdm()
        elif enter == '2':
            UpdateForDoct()
        elif enter == '3':
            break
        else:
            print("\nMohon maaf, nomor halaman yang Anda masukkan tidak valid!")


# DELETE MENU : delete data (access for doctors only)
def SubMenu4():
    while True:
        width = 60
        print("\n")
        enter = input(f'''
            {"Menghapus Data Pasien".center(width)}
            {("~"*36).center(width)}
            1. Hapus Data Pasien
            2. Kembali ke Halaman Utama\n
            Masukkan nomor halaman yang ingin dituju: ''')
        if enter == '1':
            DelData()
        elif enter == '2':
            break
        else:
            print("\nMohon maaf, nomor halaman yang Anda masukkan tidak valid!")






## FUNCTIONS ##

# Functions in SubMenu1 #

def ShowDatabase():
    if patient_database == {}:
        print("\nMohon maaf, data yang Anda cari tidak ditemukan!")
    else:     
        width = 60
        print("\n")
        print("BASIS DATA PASIEN KLINIK drg.NOVA".center(width))
        print(("`"*45).center(width))
        table = []
        for a,b in patient_database.items():
            table.append([
                a,
                b['name'],
                b['sex'],
                b['birthdate'],
                b['city'],
                b['phone'],
                b['diagnosis'],
                b['treatment']])
        print(tabulate(table,
                        headers=['ID',
                                'Nama',
                                'Sex',
                                'Tgl.Lahir',
                                'Kota',
                                'No.Telepon',
                                'Diagnosis',
                                'Tindakan'],
                        tablefmt='rounded_grid',
                        colalign=['center',
                                'left',
                                'center',
                                'center',
                                'center',
                                'center',
                                'left',
                                'left']))

def FindID():
    input_id = input("\nMasukkan ID pasien yang ingin dicari: ").strip().upper()
    if not input_id:
        print("\nKata kunci yang Anda masukkan tidak valid!")
        return None
    elif input_id in patient_database:
        patient_table(input_id)
    else:
        print("\nMohon maaf, data yang Anda cari tidak ditemukan!")

def patient_table(input_id):     # also used in UpdateForAdm, UpdateforDoct, and DelData functions
    a = patient_database[input_id]
    width = 60
    print("\n")
    print("BASIS DATA PASIEN KLINIK drg.NOVA".center(width))
    print(("`"*45).center(width))
    birthdate = datetime.strptime(a['birthdate'],'%d-%m-%Y').date()
    today = date.today()
    age = today.year - birthdate.year
    table=[[input_id,
            a['name'],
            a['sex'],
            a['birthdate'],
            age,
            a['city'],
            a['phone'],
            a['diagnosis'],
            a['treatment']]]
    print(tabulate(table,
                   headers=['ID',
                            'Nama',
                            'Sex',
                            'Tgl.Lahir',
                            'Usia',
                            'Kota',
                            'No.Telepon',
                            'Diagnosis',
                            'Tindakan'],
                    tablefmt='rounded_grid',
                    colalign=['center',
                              'left',
                              'center',
                              'center',
                              'center',
                              'center',
                              'center',
                              'left',
                              'left']))

def FindName():
    locate = input("\nMasukkan nama pasien yang ingin dicari: ").strip().title()
    if not locate:
        print("\nKata kunci yang Anda masukkan tidak valid!")
        return None
    
    table = []
    for a,b in patient_database.items():
        if locate in b['name']:
            table.append([
                a,
                b['name'],
                b['sex'],
                b['birthdate'],
                b['city'],
                b['phone'],
                b['diagnosis'],
                b['treatment']])
    if table:                           # if table not empty >> True >> condition fulfilled >> execute
        width = 60
        print("\n")
        print("BASIS DATA PASIEN KLINIK drg.NOVA".center(width))
        print(("`"*45).center(width))
        print(tabulate(table,
                        headers=['ID',
                                'Nama',
                                'Sex',
                                'Tgl.Lahir',
                                'Kota',
                                'No.Telepon',
                                'Diagnosis',
                                'Tindakan'],
                        tablefmt='rounded_grid',
                        colalign=['center',
                            'left',
                            'center',
                            'center',
                            'center',
                            'center',
                            'left',
                            'left']))
    else:
        print(f"\nMohon maaf, pasien dengan nama {locate} tidak terdaftar di basis data!")

def FindS():
    locate = input("\nMasukkan jenis kelamin pasien yang ingin dicari (P/L): ").strip().title()
    if not locate:
        print("\nKata kunci yang Anda masukkan tidak valid!")
        return None
    
    table = []

    for a,b in patient_database.items():
        if locate in b['sex']:
            table.append([
                a,
                b['name'],
                b['sex'],
                b['birthdate'],
                b['city'],
                b['phone'],
                b['diagnosis'],
                b['treatment']]) 
    if table:
        width = 60
        print("\n")
        print("BASIS DATA PASIEN KLINIK drg.NOVA".center(width))
        print(("`"*45).center(width))
        print(tabulate(table,
                        headers=['ID',
                                'Nama',
                                'Sex',
                                'Tgl.Lahir',
                                'Kota',
                                'No.Telepon',
                                'Diagnosis',
                                'Tindakan'],
                        tablefmt='rounded_grid',
                        colalign=['center',
                            'left',
                            'center',
                            'center',
                            'center',
                            'center',
                            'left',
                            'left']))      
    else:
        print("\nMohon maaf, data yang Anda cari tidak ditemukan!")

def DisplayAge():
    if patient_database == {}:
        print("\nMohon maaf, data yang Anda cari tidak ditemukan!")
    else:
        width = 60
        print("\n")
        print("BASIS DATA PASIEN KLINIK drg.NOVA".center(width))
        print(("`"*45).center(width))
        table = []
        for a,b in patient_database.items():
            birthdate = datetime.strptime(b['birthdate'],'%d-%m-%Y').date()     # make new variable instead of overwrite the value
            today = date.today()
            age = today.year - birthdate.year
            table.append([
                    a,
                    b['name'],
                    b['sex'],
                    age,                                                        # insert the new variable
                    b['city'],
                    b['phone'],
                    b['diagnosis'],
                    b['treatment']])
        print(tabulate(table,
                        headers=['ID',
                                'Nama',
                                'Sex',
                                'Usia',                                         # insert the header name
                                'Kota',
                                'No.Telp',
                                'Diagnosis',
                                'Tindakan'],
                        tablefmt='rounded_grid',
                        colalign=['center',
                                'left',
                                'center',
                                'center',
                                'center',
                                'center',
                                'left',
                                'left']))    

def FindCity():
    locate = input("\nMasukkan kota tempat tinggal pasien yang ingin dicari: ").title()
    if not locate:
        print("\nKata kunci yang Anda masukkan tidak valid!")
        return None

    table = []
    for a,b in patient_database.items():
        if locate in b['city']:
            table.append([
                a,
                b['name'],
                b['sex'],
                b['birthdate'],
                b['city'],
                b['phone'],
                b['diagnosis'],
                b['treatment']])
    if table:
        width = 60
        print("\n")
        print("BASIS DATA PASIEN KLINIK drg.NOVA".center(width))
        print(("`"*45).center(width))
        print(tabulate(table,
                        headers=['ID',
                                'Nama',
                                'Sex',
                                'Tgl.Lahir',
                                'Kota',
                                'No.Telepon',
                                'Diagnosis',
                                'Tindakan'],
                        tablefmt='rounded_grid',
                        colalign=['center',
                            'left',
                            'center',
                            'center',
                            'center',
                            'center',
                            'left',
                            'left']))
    else:
        print(f"\nMohon maaf, pasien yang tinggal di kota {locate} tidak terdaftar di basis data!")

def FindDgn():
    locate = input("\nMasukkan diagnosis dokter untuk mencari data pasien: ").lower()
    if not locate:
        print("\nKata kunci yang Anda masukkan tidak valid!")
        return None

    table = []
    for a,b in patient_database.items():
        if locate in b['diagnosis']:
            table.append([
                a,
                b['name'],
                b['sex'],
                b['birthdate'],
                b['city'],
                b['phone'],
                b['diagnosis'],
                b['treatment']])
    if table:
        width = 60
        print("\n")
        print("BASIS DATA PASIEN KLINIK drg.NOVA".center(width))
        print(("`"*45).center(width))
        print(tabulate(table,
                        headers=['ID',
                                'Nama',
                                'Sex',
                                'Tgl.Lahir',
                                'Kota',
                                'No.Telepon',
                                'Diagnosis',
                                'Tindakan'],
                        tablefmt='rounded_grid',
                        colalign=['center',
                            'left',
                            'center',
                            'center',
                            'center',
                            'center',
                            'left',
                            'left']))
    else:
        print(f"\nMohon maaf, data pasien dengan diagnosis '{locate}' tidak ditemukan!")

def FindTrt():
    locate = input("\nMasukkan tindakan dokter untuk mencari data pasien: ").lower()
    if not locate:
        print("\nKata kunci yang Anda masukkan tidak valid!")
        return None

    table = []
    for a,b in patient_database.items():
        if locate in b['treatment']:
            table.append([
                a,
                b['name'],
                b['sex'],
                b['birthdate'],
                b['city'],
                b['phone'],
                b['diagnosis'],
                b['treatment']])
    if table:
        width = 60
        print("\n")
        print("BASIS DATA PASIEN KLINIK drg.NOVA".center(width))
        print(("`"*45).center(width))
        print(tabulate(table,
                        headers=['ID',
                                'Nama',
                                'Sex',
                                'Tgl.Lahir',
                                'Kota',
                                'No.Telepon',
                                'Diagnosis',
                                'Tindakan'],
                        tablefmt='rounded_grid',
                        colalign=['center',
                            'left',
                            'center',
                            'center',
                            'center',
                            'center',
                            'left',
                            'left']))
    else:
        print(f"\nMohon maaf, data pasien dengan tindakan '{locate}' tidak ditemukan!")

def FindEmpty():
    if patient_database == {}:
        print("\nMohon maaf, data yang Anda cari tidak ditemukan!")
        return None
    
    table = []
    for a,b in patient_database.items():
        if "*" in b['diagnosis'] or "*" in b['treatment']:
            table.append([
                a,
                b['name'],
                b['sex'],
                b['birthdate'],
                b['city'],
                b['phone'],
                b['diagnosis'],
                b['treatment']])
    if table:
        width = 60
        print("\n")
        print("BASIS DATA PASIEN KLINIK drg.NOVA".center(width))
        print(("`"*45).center(width))
        print(tabulate(table,
                        headers=['ID',
                            'Nama',
                            'Sex',
                            'Tgl.Lahir',
                            'Kota',
                            'No.Telepon',
                            'Diagnosis',
                            'Tindakan'],
                        tablefmt='rounded_grid',
                        colalign=['center',
                                'left',
                                'center',
                                'center',
                                'center',
                                'center',
                                'left',
                                'left']))
    else:
        print("\nData diagnosis dan tindakan yang kosong tidak ditemukan!")
        




# Function in SubMenu2 #

def AddNewData():
    global last_id      # make last_id increases globally
    while True:
        addname = input("Masukkan nama pasien: ").strip().title()
        if not addname:
            print("\nMohon isi nama pasien!")
        elif not addname.replace(" ","").isalpha():
            print("\nMohon masukkan nama yang valid!")
        else:
            break

    while True:
        adds = input("Masukkan jenis kelamin pasien (P/L): ").strip().title()
        if not adds:
            print("\nMohon isi jenis kelamin pasien!")
        elif adds.isalpha() == False:
            print("\nMohon masukkan jenis kelamin yang valid (P/L)!")
        elif adds != 'P' and adds != 'L':
            print("\nMohon masukkan jenis kelamin yang valid (P/L)!")            
        else:
            break

    while True:
        addbd = input("Masukkan tanggal lahir pasien (dd-mm-yyyy): ").strip()
        if not addbd:
            print("\nMohon isi tanggal lahir pasien (dd-mm-yyyy)!")
            continue
        try:
            addbd = datetime.strptime(addbd,'%d-%m-%Y').strftime('%d-%m-%Y')    # datetime.strptime() >> set format as dd-mm-yyyy
        except ValueError:                                                      # .strftime() >> transform back to str
            print("\nFormat tanggal lahir belum sesuai (dd-mm-yyyy)!")
            continue
        else:
            break

    while True:
        addcity = input("Mohon masukkan kota tempat tinggal pasien: ").strip().title()
        if not addcity:
            print("\nMohon isi kota tempat tinggal pasien!")
        elif addcity.replace(" ","").isnumeric() == True:
            print("\nMohon masukkan nama kota yang valid!")
        else:
            break

    while True:
        addno = input("Mohon masukkan no. telepon pasien: ").strip()
        if not addno:
            print("\nMohon isi no. telepon pasien!")
        elif addno.isnumeric() == False:
            print("\nMohon masukkan no. telepon yang valid!")            
        else:
            break

    last_id+=1
    patient_id = 'DGN'+addname[:2].upper()+adds.upper()+str(last_id)        # auto-generate
    new_data = {'name':addname,
                 'sex':adds,
                 'birthdate':addbd,
                 'city':addcity,
                 'phone':addno,
                 'diagnosis':'***menunggu diagnosis dari dokter',
                 'treatment':'***menunggu tindakan dari dokter'}

    found = False                                                           # check for duplicate ID
    if patient_id in patient_database == True:                              # but the block should not work due to auto-generated ID
        found = True
        print("\nMohon maaf, data yang Anda masukkan telah terdaftar di basis data!")   

    if found == False:
        while True:
            recheck = input(f'''
                Anda yakin ingin menambahkan data baru pasien berikut:\n
                    Nama: {addname}
                    Jenis Kelamin: {adds}
                    Tanggal Lahir: {addbd}
                    Kota Tempat Tinggal: {addcity}
                    No. Telepon: {addno}\n
                ke dalam basis data?\n
                    1. Ya
                    2. Tidak
                Pilih jawaban: ''').strip() 
            if recheck == '1':     
                patient_database[patient_id] = new_data
                print(f"\nPasien dengan ID {patient_id} telah berhasil ditambahkan ke basis data!")
                break
            elif recheck == '2':
                last_id-=1
                print("\nPenambahan data pasien dibatalkan.")
                break
            else:
                print("\nMohon maaf, nomor jawaban yang Anda masukkan tidak valid!")
                continue





# Functions in SubMenu3 #

def UpdateForAdm():
    while True:
        print("\n")
        input_id = input("\nMasukkan ID pasien yang ingin diubah: ").strip().upper()
        if input_id in patient_database:
            patient_table(input_id)
            width = 60
            update = input(f'''
            {"Ubah Data Pasien Berdasarkan:".center(width)}
            {("~"*31).center(width)}
            1. Nama
            2. Jenis Kelamin
            3. Tanggal Lahir
            4. Kota Tempat Tinggal
            5. No. Telepon
            6. Kembali ke Sub-halaman Mengubah Data Pasien\n
            Masukkan nomor kata kunci yang ingin diubah: ''').strip()
            if update == '1':
                newname = input("\nMasukkan nama baru pasien: ").strip().title()
                if not newname:
                    print("\nMohon masukkan nama pasien!")
                    print(("-"*60).center(width))
                elif newname.replace(" ","").isalpha() == False:
                    print("\nMohon masukkan nama yang valid!")
                    print(("-"*60).center(width))
                else:
                    recheck = input(f'''
                    Anda yakin ingin mengubah nama pasien {input_id}?
                        1. Ya
                        2. Tidak
                    Pilih nomor jawaban: ''').strip()
                    if recheck == '1':
                        patient_database[input_id]['name'] = newname
                        print(f"\nNama pasien dengan ID {input_id} telah berhasil diubah!")
                        break
                    elif recheck == '2':
                        print("\nPerubahan telah dibatalkan.")
                    else:
                        print("\nMohon maaf, nomor jawaban yang Anda masukkan tidak valid!")


            elif update == '2':
                newsex = input("\nMasukkan jenis kelamin pasien (P/L): ").strip().title()
                if not newsex:
                    print("\nMohon masukkan jenis kelamin pasien (P/L)!")
                    print(("-"*60).center(width))
                elif newsex != 'P' and newsex != 'L':
                    print("\nMohon masukkan jenis kelamin yang valid (P/L)!")
                    print(("-"*60).center(width))
                else:
                    recheck = input(f'''
                    Anda yakin ingin mengubah jenis kelamin pasien {input_id}?
                        1. Ya
                        2. Tidak
                    Pilih nomor jawaban: ''').strip()
                    if recheck == '1':
                        patient_database[input_id]['sex'] = newsex
                        print(f"\nJenis kelamin pasien dengan ID {input_id} telah berhasil diubah!")
                        break
                    elif recheck == '2':
                        print("\nPerubahan telah dibatalkan.")
                    else:
                        print("\nMohon maaf, nomor jawaban yang Anda masukkan tidak valid!")


            elif update == '3':
                newdate = input("\nMasukkan tanggal lahir pasien (dd-mm-yyyy): ").strip()
                if not newdate:
                    print("\nMohon masukkan tanggal lahir pasien!")
                    print(("-"*60).center(width))
                    continue
                try:
                    newdate = datetime.strptime(newdate,'%d-%m-%Y').strftime('%d-%m-%Y')
                except:
                    print("\nFormat tanggal lahir belum sesuai!")
                    print(("-"*60).center(width))
                    continue
                else:
                    recheck = input(f'''
                    Anda yakin ingin mengubah tanggal lahir pasien {input_id}?
                        1. Ya
                        2. Tidak
                    Pilih nomor jawaban: ''').strip()
                    if recheck == '1':
                        patient_database[input_id]['birthdate'] = newdate
                        print(f"\nTanggal lahir pasien dengan ID {input_id} telah berhasil diubah!")
                        break
                    elif recheck == '2':
                        print("\nPerubahan telah dibatalkan.")
                    else:
                        print("\nMohon maaf, nomor jawaban yang Anda masukkan tidak valid!")


            elif update == '4':
                newcity = input("\nMasukkan kota tempat tinggal pasien: ").strip().title()
                if not newcity:
                    print("\nMohon masukkan kota tempat tinggal pasien!")
                    print(("-"*60).center(width))
                elif newcity.replace(" ","").isnumeric() == True:
                    print("\nMohon masukkan nama kota yang valid!")
                    print(("-"*60).center(width))
                else:
                    recheck = input(f'''
                    Anda yakin ingin mengubah kota tempat tinggal pasien {input_id}?
                        1. Ya
                        2. Tidak
                    Pilih nomor jawaban: ''').strip()
                    if recheck == '1':
                        patient_database[input_id]['city'] = newcity
                        print(f"\nKota tempat tinggal pasien dengan ID {input_id} telah berhasil diubah!")
                        break
                    elif recheck == '2':
                        print("\nPerubahan telah dibatalkan.")                
                    else:
                        print("\nMohon maaf, nomor jawaban yang Anda masukkan tidak valid!")


            elif update == '5':
                newphone = input("\nMasukkan nomor telepon baru pasien: ").strip()
                if not newphone:
                    print("\nMohon masukkan nomor telepon pasien!")
                    print(("-"*60).center(width))                    
                elif newphone.isnumeric() == False:
                    print("\nMohon masukkan nomor telepon yang valid!")
                    print(("-"*60).center(width))
                else:
                    recheck = input(f'''
                    Anda yakin ingin mengubah nomor telepon pasien {input_id}?
                        1. Ya
                        2. Tidak
                    Pilih nomor jawaban: ''').strip()
                    if recheck == '1':
                        patient_database[input_id]['phone'] = newphone
                        print(f"\nNomor telepon pasien dengan ID {input_id} telah berhasil diubah!")
                        break
                    elif recheck == '2':
                        print("\nPerubahan telah dibatalkan.")                
                    else:
                        print("\nMohon maaf, nomor jawaban yang Anda masukkan tidak valid!")

            elif update == '6':
                break
            
            else:
                print("\nMohon maaf, nomor kata kunci yang Anda masukkan tidak valid!")

        else:
            print("\nMohon maaf, data yang Anda cari tidak ditemukan!")
            break

def UpdateForDoct():
    width = 60
    password = input("\nUntuk kebutuhan verifikasi dokter, mohon masukkan password Anda: ")
    print(("-"*80).center(width))    
    if password in dentist_database:
        while True:
            print("\n")
            print(f"\nSelamat Datang, {dentist_database[password]}!")
            input_id = input("\nMasukkan ID pasien yang ingin diubah: ").upper()
            if input_id in patient_database:
                patient_table(input_id)
                width = 60
                update = input(f'''
                {"Ubah Data Pasien Berdasarkan:".center(width)}
                {("~"*31).center(width)}
                1. Diagnosis
                2. Tindakan
                3. Kembali ke Sub-halaman Mengubah Data Pasien\n
                Masukkan nomor kata kunci yang ingin diubah: ''')
                if update == '1':
                    newdgn = input(f'''
                    Masukkan diagnosis baru
                    atau
                    kosongkan (ketik enter) untuk menghapus diagnosis terhadap pasien {input_id}: ''').strip().lower()
                    if not newdgn:
                        scnd = input(f'''
                        Anda yakin ingin menghapus diagnosis untuk pasien {input_id}?
                        (menghapus diagnosis untuk sementara, perubahan bisa dilakukan kapanpun.)
                            1. Ya
                            2. Tidak
                        Pilih nomor jawaban: ''').strip()
                        if scnd == '1':
                            patient_database[input_id]['diagnosis'] = "***menunggu diagnosis dari dokter"
                            print(f"\nDiagnosis terhadap pasien {input_id} telah dihapus.")
                            print(("-"*60).center(width))
                            break
                        elif scnd == '2':
                            print("\nPerubahan telah dibatalkan.")
                        else:
                            print("\nMohon maaf, nomor jawaban yang Anda masukkan tidak valid!")                   
                    
                    elif newdgn.replace(" ","").isnumeric():
                        print("\nMohon masukkan diagnosis yang valid!")    
                        print(("-"*60).center(width))                

                    else:
                        recheck = input(f'''
                        Anda yakin ingin mengubah diagnosis untuk pasien {input_id}?
                            1. Ya
                            2. Tidak
                        Pilih nomor jawaban: ''').strip()
                        if recheck == '1':
                            patient_database[input_id]['diagnosis'] = newdgn
                            print(f"\nDiagnosis untuk pasien dengan ID {input_id} telah berhasil diubah!")
                            print(("-"*60).center(width))
                            break
                        elif recheck == '2':
                            print("\nPerubahan telah dibatalkan.")
                        else:
                            print("\nMohon maaf, nomor jawaban yang Anda masukkan tidak valid!")


                elif update == '2':
                    newtrt = input(f'''
                    Masukkan tindakan baru
                    atau
                    kosongkan (ketik enter) untuk menghapus tindakan terhadap pasien {input_id}: ''').strip().lower()
                    if not newtrt:
                        scnd = input(f'''
                        Anda yakin ingin menghapus tindakan untuk pasien {input_id}?
                        (menghapus tindakan untuk sementara, perubahan bisa dilakukan kapanpun.)
                            1. Ya
                            2. Tidak
                        Pilih nomor jawaban: ''').strip()
                        if scnd == '1':
                            patient_database[input_id]['treatment'] = "***menunggu tindakan dari dokter"
                            print(f"\nTindakan terhadap pasien {input_id} telah dihapus.")
                            print(("-"*60).center(width))
                            break
                        elif scnd == '2':
                            print("\nPerubahan telah dibatalkan.")
                        else:
                            print("\nMohon maaf, nomor jawaban yang Anda masukkan tidak valid!")

                    elif newtrt.replace(" ","").isnumeric() == True:
                        print("\nMohon masukkan tindakan yang valid!")   
                        print(("-"*60).center(width))

                    else:
                        recheck = input(f'''
                        Anda yakin ingin mengubah tindakan terhadap pasien {input_id}?
                            1. Ya
                            2. Tidak
                        Pilih nomor jawaban: ''').strip()
                        if recheck == '1':
                            patient_database[input_id]['treatment'] = newtrt
                            print(f"\nTindakan terhadap pasien dengan ID {input_id} telah berhasil diubah!")
                            print(("-"*60).center(width))
                            break
                        elif recheck == '2':
                            print("\nPerubahan telah dibatalkan.")
                        else:
                            print("\nMohon maaf, nomor jawaban yang Anda masukkan tidak valid!")

                elif update == '3':
                    break

                else:
                    print("\nMohon maaf, nomor kata kunci yang Anda masukkan tidak valid!")

            else:
                print("\nMohon maaf, data yang Anda cari tidak ditemukan!")
                break
    else:
        print("\nMohon maaf, verifikasi gagal!")
        print("Perubahan data diagnosis dan tindakan terhadap pasien hanya bisa dilakukan oleh dokter gigi.")





# Function in SubMenu4 #

def DelData():
    width = 60
    password = input("\nUntuk kebutuhan verifikasi dokter, mohon masukkan password Anda: ")
    print(("-"*80).center(width))    
    if password in dentist_database:
        print("\n")
        print(f"\nSelamat Datang, {dentist_database[password]}!")
        input_id = input("\nMasukkan ID pasien yang ingin dihapus: ").strip().upper()
        if input_id in patient_database:
            patient_table(input_id)
            recheck = input(f'''
            Anda yakin ingin menghapus seluruh data pasien {input_id} secara permanen?
                1. Ya
                2. Tidak
            Pilih nomor jawaban: ''')
            if recheck == '1':
                del patient_database[input_id]
                print(f"\nData pasien dengan ID {input_id} telah berhasil dihapus!")
            elif recheck == '2':
                print(f"\nPenghapusan data pasien {input_id} dibatalkan.")
            else:
                print("\nMohon maaf, nomor jawaban yang Anda masukkan tidak valid!")

        else:
            print("\nMohon maaf, data yang Anda cari tidak ditemukan!")

    else:
        print("\nMohon maaf, verifikasi gagal!")
        print("Penghapusan data pasien hanya bisa dilakukan oleh dokter gigi.")       



MainMenu()