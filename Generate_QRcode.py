import qrcode
import os

def create_qr(link):
    try:
        # Validate the input to ensure it's a valid URL
        if not link.startswith("http://") and not link.startswith("https://"):
            raise ValueError("The input must be a valid URL starting with 'http://' or 'https://'.")
        
        # Create a QRCode instance with specified error correction for better quality
        qr = qrcode.QRCode(
            version=1,  # Version 1: smallest size (21x21)
            error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction
            box_size=10,  # Size of each box
            border=4,  # Width of the border
        )
        
        # Add the provided link to the QR code
        qr.add_data(link)
        qr.make(fit=True)

        # Create the image with a custom background and foreground color
        img = qr.make_image(fill_color="black", back_color="white")

        # Save the image in the current working directory
        output_file = "qr_code.png"
        img.save(output_file)
        print("QR code generated and saved as '{}' in the directory: {}".format(output_file, os.getcwd()))

    except ValueError as e:
        print("Error: {}".format(e))
    except Exception as e:
        print("An unexpected error occurred: {}".format(e))

# User input for the link
link = input("Enter the URL to generate a QR code: ").strip()
create_qr(link)
