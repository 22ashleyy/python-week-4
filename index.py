filename = input("Enter the filename to read: ")

try:
  with open(filename, 'r') as file:
    content = file.read()
except FileNotFoundError:
  print(f"Error: The file '{filename}' does not exist")
except PermissionError:
  print(f"Error you do not have permission to read '{filename}'.")
except Exception as e:
  print(f"An unxpected error occured: {e}")
else:
  modified_content = content.upper()

  new_filename = "modified_" + filename
  with open(new_filename, 'w') as new_file:
    new_file.write(modified_content)

  print(f"Modified content written to '{new_filename}'.")