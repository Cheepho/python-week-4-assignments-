# File Read & Write Challenge

# Read from input file
with open("input.txt", "r") as infile:
    content = infile.read()

# Modify content (convert to uppercase)
modified_content = content.upper()

# Write modified content to output file
with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("✅ File has been read, modified, and written to output.txt successfully!")



# Error Handling Lab

filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as f:
        data = f.read()
        print("\n📄 File Content:\n")
        print(data)

except FileNotFoundError:
    print("❌ Error: The file does not exist.")
except PermissionError:
    print("❌ Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"⚠️ An unexpected error occurred: {e}")

