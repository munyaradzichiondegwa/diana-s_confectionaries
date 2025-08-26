import base64
import os

def image_file_to_data_uri(filepath):
    """
    Reads an image file and converts it to a Base64 encoded Data URI.

    Args:
        filepath (str): The path to the image file.

    Returns:
        str: The Base64 Data URI, ready for use in HTML, or an error string.
    """
    try:
        # Determine the image's MIME type based on its file extension.
        # This is crucial for the browser to understand what kind of image it is.
        ext = filepath.split('.')[-1].lower()
        if ext in ['jpg', 'jpeg']:
            mime_type = 'image/jpeg'
        elif ext == 'png':
            mime_type = 'image/png'
        elif ext == 'gif':
            mime_type = 'image/gif'
        elif ext == 'svg':
            mime_type = 'image/svg+xml'
        else:
            # If the format is unsupported, return an error.
            return f"Error: Unsupported image format '{ext}'"

        # Open the image file in binary read mode ('rb').
        # This is essential for reading image data correctly.
        with open(filepath, 'rb') as image_file:
            # Read the entire binary content of the file.
            binary_data = image_file.read()
        
        # Encode the binary data into Base64.
        base64_encoded_bytes = base64.b64encode(binary_data)
        
        # Decode the Base64 bytes into a string that can be used in HTML.
        base64_string = base64_encoded_bytes.decode('utf-8')
        
        # Format the final Data URI string with the correct MIME type.
        data_uri = f"data:{mime_type};base64,{base64_string}"
        
        return data_uri
            
    except FileNotFoundError:
        return f"Error: The file '{filepath}' was not found."
    except Exception as e:
        return f"An error occurred: {e}"

# --- Main execution ---
if __name__ == "__main__":
    # ===================================================================
    # ==> STEP 1: SELECT YOUR IMAGE FILE HERE <==
    #
    # Change the value of 'image_path' to the name of your image file.
    # For example: 'images/cake_photo.jpg' or 'dessert_box.png'
    # ===================================================================
    image_path = 'images/image5.jpg'  # <--- CHANGE THIS FILENAME
    
    # --- The rest of the script processes the file you selected ---

    # Check if the file you specified actually exists before proceeding.
    if os.path.exists(image_path):
        filename = os.path.basename(image_path)
        print(f"Processing image: '{filename}'...")
        
        # Convert the actual image file to a Base64 Data URI
        data_uri = image_file_to_data_uri(image_path)
        
        # Print the final result
        print("\n--- Image Data URI (Copy the entire line below) ---")
        print(data_uri)
        print("-----------------------------------------------------\n")
        
    else:
        # If the file isn't found, print a helpful error message.
        print(f"--- ERROR ---")
        print(f"The file '{image_path}' was not found.")
        print("Please check that the file name and path are correct and try again.")
        print("-------------\n")