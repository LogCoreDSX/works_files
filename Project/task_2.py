
print("--- Start Program ---\n")
while True:
    input_str = input(" > Enter the search string = ")
    main_str = input_str.strip()
    if main_str == "":
        print("Error. String NULL !\n")
    else:
        break
target_file = 'resource/text.txt'
number_str = 0
rep_list = []
try:
    with open(target_file, 'r') as main_file:
        for i in main_file:
            number_str += 1
            current_str = i.split()
            for j in current_str:
                if j.lower() == main_str.lower():
                    rep_list.append(number_str)
except FileNotFoundError:
    print("\nError ! File Not Found")
    exit()
final_list = set(rep_list)
count_find_str = len(final_list)
with open('resource/result/search_results.txt', 'w+') as final_file:
    final_file.write("- Search Results - \n\n")
    final_file.write(f"Target file = {target_file}\n")
    final_file.write(f"Search string = {main_str}\n")
    if count_find_str == 0:
        final_file.write(f"The search string was not found in the file")
    else:
        final_file.write(f"Number of string found = {count_find_str}\n")
        final_file.write(f"Found here line = {final_list}")
    final_file.seek(0)
    text = final_file.read()
    print(f"\n{text}")
print("\n--- End Program ---")