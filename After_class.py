# Create an initial file to work with
with open("File1.txt", "w") as f:
    f.write("Original content line.\n")

# 1. READ MODE ('r') - Only for reading. File must exist.
print("--- Reading File ---")
try:
    with open("File1.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("File1.txt not found.")

# 2. APPEND MODE ('a') - Adds new data to the end without deleting old data.
with open("File1.txt", "a") as f:
    f.write("This line is appended.\n")
print("Data appended successfully.")

# 3. WRITE MODE ('w') - Overwrites the entire file! Be careful.
with open("File1.txt", "w") as f:
    f.write("The file has been completely overwritten.\n")
print("File content replaced using 'w' mode.")

# 4. READ & WRITE MODE ('r+') - Opens for both without deleting current data.
# It starts at the beginning of the file.
with open("File1.txt", "r+") as f:
    content = f.read()
    f.seek(0)  # Move pointer to the start to make a change
    f.write("MODIFIED")
print("Specific bytes changed using 'r+' mode.")

# Final check of the content
with open("File1.txt", "r") as f:
    print("\n--- Final Content ---")
    print(f.read())
