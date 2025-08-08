rekrutmen = {
    'karyawan1': {
        'nama': 'Diana',
        'posisi': 'Developer',
        'gaji': 7000000
    },
    'karyawan2': {
        'nama': 'Rafan',
        'posisi': 'Designer',
        'gaji': 6000000
    },
    'karyawan3': {
        'nama': 'Segaf',
        'posisi': 'Manager',
        'gaji': 10000000
    }
}

# a. Loop Dictionaries
print("Data Rekrutmen Karyawan:")
for key, value in rekrutmen.items():
    print(f"{key}: {value}")

# b. Pengecekan terhadap key tertentu
print(type('karyawan1'))
keys_to_check = ['karyawan1', 'karyawan4', 'karyawan2']
for key in keys_to_check:
    if key in rekrutmen:
        print(f"{key} ada dalam data rekrutmen.")
    else:
        print(f"{key} tidak ada dalam data rekrutmen.")

# c. Menambahkan item baru
rekrutmen['karyawan4'] = {
    'nama': 'Diana',
    'posisi': 'Tester',
    'gaji': 5000000
}
rekrutmen['karyawan5'] = {
    'nama': 'Ekso',
    'posisi': 'HR',
    'gaji': 8000000
}

print("\nSetelah penambahan item:")
for key, value in rekrutmen.items():
    print(f"{key}: {value}")

# d. Mengubah item dengan perintah pop dan popitem
# Menggunakan pop untuk menghapus karyawan1
removed_karyawan1 = rekrutmen.pop('karyawan1')
print(f"\nKaryawan yang dihapus (pop): {removed_karyawan1}")

# Menggunakan pop item untuk menghapus item terakhir
removed_last_item = rekrutmen.popitem()
print(f"Karyawan yang dihapus (popitem): {removed_last_item}")

print("\nSetelah penghapusan item:")
for key, value in rekrutmen.items():
    print(f"{key}: {value}")

# e. Menyalin dictionaries ke dictionaries yang baru
rekrutmen_copy = rekrutmen.copy()
rekrutmen_dict = dict(rekrutmen)

print("\nDictionaries asli:")
for key, value in rekrutmen.items():
    print(f"{key}: {value}")

print("\nDictionaries salinan (copy()):")
for key, value in rekrutmen_copy.items():
    print(f"{key}: {value}")

print("\nDictionaries salinan (dict()):")
for key, value in rekrutmen_dict.items():
    print(f"{key}: {value}")

# f. Nested dictionaries
nested_rekrutmen = {
    'departemen1': {
        'nama_departemen': 'IT',
        'karyawan': {
            'karyawan1': {
                'nama': 'Diana',
                'posisi': 'Developer'
            },
            'karyawan2': {
                'nama': 'Rafan',
                'posisi': 'Designer'
            }
        }
    },
    'departemen2': {
        'nama_departemen': 'HR',
        'karyawan': {
            'karyawan3': {
                'nama': 'Segaf',
                'posisi': 'Manager'
            },
            'karyawan4': {
                'nama': 'Diana',
                'posisi': 'Tester'
            }
        }
    }
}

print("\nNested Dictionaries:")
for dept_key, dept_value in nested_rekrutmen.items():
    print(f"{dept_key}: {dept_value}")