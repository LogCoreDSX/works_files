
def sort_alphabet(words_list_a): # Функция сортировки по алфавиту
    file_path = "resource/result/sorted_alphabetically.txt"
    sorted_alphabet = sorted(words_list_a)
    with open(file_path, "w") as f1:
        for i in sorted_alphabet:
            f1.write(f"{i}\n")
        print("> Save in file ",file_path)

def resort_alphabet(words_list_b): # Функция сортировки по алфавиту в обр.порядке
    file_path = "resource/result/sorted_reverse.txt"
    resorted_alphabet = sorted(words_list_b, reverse = True)
    with open(file_path, "w") as f2:
        for i in resorted_alphabet:
            f2.write(f"{i}\n")
        print("> Save in file ",file_path)

def len_sort(words_list_c): # Функция сортировки по длинее от самого короткого
    file_path = "resource/result/sorted_by_length.txt"
    len_sorted = sorted(words_list_c, key = len)
    with open(file_path, "w") as f3:
        for i in len_sorted:
            f3.write(f"{i}\n")
        print("> Save in file ",file_path)

# Главная часть

print("-- Start Program --\n")
try:
    with open("resource/words.txt", "r") as file_main:
        words_list = []
        file_data1 = file_main.readlines()
        for item in file_data1:
            file_data2 = item.strip()
            words_list.append(file_data2.lower())
except FileNotFoundError:
    print("\nError. File Not Found !")
    exit()

sort_alphabet(words_list)
resort_alphabet(words_list)
len_sort(words_list)
print("\n<- Success ->\n")
print("-- End Program --\n")



