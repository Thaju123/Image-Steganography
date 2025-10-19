from PIL import Image
import numpy as np

def text_to_binary(text):
    """Convert text to a binary string."""
    return ''.join(format(ord(c), '08b') for c in text)

def binary_to_text(binary_str):
    """Convert binary string back to text."""
    chars = [binary_str[i:i+8] for i in range(0, len(binary_str), 8)]
    return ''.join(chr(int(c, 2)) for c in chars)

def encode_image(image_path, message, output_path):
    img = Image.open(image_path)
    img = img.convert('RGB')
    data = np.array(img)

    # Convert to unsigned 8-bit int explicitly
    flat_data = data.flatten().copy().astype(np.uint8)

    binary_msg = text_to_binary(message) + '1111111111111110'  # End marker

    if len(binary_msg) > len(flat_data):
        raise ValueError("Message too long to encode in image.")

    for i in range(len(binary_msg)):
        flat_data[i] = (flat_data[i] & 254) | int(binary_msg[i])  # 254 is 0b11111110 to zero LSB

    encoded_data = flat_data.reshape(data.shape)
    encoded_img = Image.fromarray(encoded_data.astype(np.uint8))
    encoded_img.save(output_path)
    print(f"Message encoded successfully in {output_path}")



def decode_image(image_path):
    """Decode and extract the hidden message from an image."""
    img = Image.open(image_path)
    img = img.convert('RGB')
    data = np.array(img)
    flat_data = data.flatten()

    binary_str = ''
    for value in flat_data:
        binary_str += str(value & 1)

    end_marker = '1111111111111110'
    end_index = binary_str.find(end_marker)
    if end_index == -1:
        print("No hidden message found.")
        return ''
    binary_str = binary_str[:end_index]
    message = binary_to_text(binary_str)
    return message

if __name__ == "__main__":
    choice = input("Choose 1 to encode, 2 to decode: ")
    
    if choice == '1':
        input_img = input("Enter input image filename (PNG): ")
        secret_msg = input("Enter message to hide: ")
        output_img = input("Enter output image filename (PNG): ")
        encode_image(input_img, secret_msg, output_img)
    
    elif choice == '2':
        encoded_img = input("Enter encoded image filename (PNG): ")
        hidden_msg = decode_image(encoded_img)
        print("Hidden message:", hidden_msg)

    else:
        print("Invalid choice.")
