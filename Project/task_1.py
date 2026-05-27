
print("--- Start Program ---\n")
with open('resource/input.txt','r') as file_main:
    try:
        file_str_full = file_main.readlines()
        str_count =  len(file_str_full)
        all_words = 0
        for i in file_str_full:
            words_list = i.split()
            count_words = len(words_list)
            all_words += count_words
        print("> Reading Successful")
    except FileNotFoundError:
        print("\nError ! File Not Found")
        exit()
with open('resource/result/statistics.txt', 'w') as file_final:
    file_final.write("- Statistics - \n\n")
    file_final.write(f"Count string = {str_count}\n")
    file_final.write(f"Count words = {all_words}")
    print("> Recording Successful\n")
    print("--- End Program ---\n")








