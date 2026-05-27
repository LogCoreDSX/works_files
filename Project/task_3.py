
print("--- Start Program ---\n")
try:
    with(
        open('resource/file1.txt', 'r') as file1,
        open('resource/file2.txt', 'r') as file2,
        open('resource/file3.txt', 'r') as file3
    ):
        file1_lines = file1.readlines()
        file2_lines = file2.readlines()
        file3_lines = file3.readlines()
        list_files_lines = [file1_lines, file2_lines,file3_lines]
except FileNotFoundError as e:
    print(f"\nError ! File Not Found\nInterpreter say : {e}")
    exit()
with open('resource/result/combined.txt', 'w') as final_file:
    for i, number_files in enumerate(list_files_lines, 1):
        final_file.write(f" -- Content file {i} -- \n")
        for j in number_files:
            final_file.write(j)
        final_file.write("\n\n")
print("- Task completed -")

print("\n--- End Program ---")