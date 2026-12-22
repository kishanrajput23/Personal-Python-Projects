import qrcode

url = input("Enter the text or URL for the QR code: ").strip() or 'Coding Buddies'  # String which the QR code represents

file_name = input("File name to save as [qrcode.png]: ").strip() or 'qrcode.png'
if not file_name.lower().endswith('.png'):
    file_name += '.png'

code_image = qrcode.make(url)    # Generate QR code

code_image.save(file_name)    # Create and save the png file

print(f"QR code saved as {file_name}")
