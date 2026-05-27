SHIFT = 3

def encrypt(final_lines): # Фунция шифровки
    print("\n - Encrypt - \n")
    str_main = final_lines.upper()
    encrypted = ''.join(
        chr((ord(c) - ord('А') + SHIFT) % 33 + ord('А'))
        for c in str_main)
    encrypt_file = open('resource/result/encrypted.txt', 'w', encoding = 'utf-8')
    encrypt_file.write(encrypted)
    encrypt_file.close()
    print(f"\nEncrypted string = {encrypted}")
    print(f"Save in file encrypted.txt ")
    print("\n- Encrypt completed -")

def decrypt(final_lines): # Фунция дешифровки
    print("\n - Decrypt - \n")
    str_main = final_lines.upper()
    decrypted = ''.join(
        chr((ord(c) - ord('А') - SHIFT) % 33 + ord('А'))
        for c in str_main)
    decrypted_file = open('resource/result/decrypted.txt', 'w', encoding = 'utf-8')
    decrypted_file.write(decrypted)
    decrypted_file.close()
    print(f"Decrypt =  {decrypted}")
    print(f"Save in file decrypted.txt ")
    print("\n- Decrypt completed -")

# Главная часть
print("\n-- Start program --\n")
try:
    with open('resource/secret.txt', 'r', encoding = 'utf-8') as prime_file:
        file_lines = prime_file.readlines()
        final_line = ''.join(file_lines)
except FileNotFoundError:
    print("Error. File Not Found !")
    print("\n-- End program --")
    exit()
while True:
    print("\n> Select mode :\n")
    print("<0> - Encrypt")
    print("<1> - Decrypt ")
    print("<2> - Exit\n")
    main_mode = input("Mode : ")
    if main_mode == "0":
        while True:
            encrypt(final_line)
            break
    elif main_mode == "1":
        while True:
            decrypt(final_line)
            break
    elif main_mode == "2":
        print("\n-- End program --")
        break
    else:
        print("NOT FOUND Mode !")
        continue
