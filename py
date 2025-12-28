import os

def modify_file_content():
    # Ask the user for the filename
    filename = input("Please enter the name of the file to read (e.g., 'input.txt'): ")

    try:
        # Attempt to open the file for reading
        with open(filename, "r") as infile:
            lines = infile.readlines()
        
        # Modify the content (adding line numbers for this example)
        modified_lines = [f"{i+1}: {line}" for i, line in enumerate(lines)]
        
        # Define the output filename
        output_filename = "modified_" + filename
        
        # Write the modified content to a new file
        with open(output_filename, "w") as outfile:
            outfile.writelines(modified_lines)
            
        print(f"🎉 Success! The modified content has been saved to '{output_filename}'.")

    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' does not exist. Please check the spelling.")
    
    except PermissionError:
        print(f"❌ Error: You do not have permission to read '{filename}'.")
    
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

# Run the lab
modify_file_content()
