import cv2
import numpy as np

def encode_message(image_path, secret_text, output_path):
    image = cv2.imread(image_path)
    if image is None:
        raise ValueError("Image not found or unable to load.")

    binary_message = ''.join(format(ord(ch), '08b') for ch in secret_text)
    binary_message += '1111111111111110'  #end marker

    data_index = 0
    binary_len = len(binary_message)

    flat_image = image.flatten()

    for i in range(len(flat_image)):
        if data_index < binary_len:
            flat_image[i] = (flat_image[i] & ~1) | int(binary_message[data_index])
            data_index += 1
        else:
            break
    encoded_image = flat_image.reshape(image.shape)

    cv2.imwrite(output_path, encoded_image)
    print(f"Message encoded and saved to {output_path}")

def decode_message(image_path):
    image = cv2.imread(image_path)
    flat_image = image.flatten()

    binary_data = ""
    for value in flat_image:
        binary_data += str(value & 1)

    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    decoded_text = ""
    for byte in all_bytes:
        if byte == '11111110': 
            break
        decoded_text += chr(int(byte, 2))
    return decoded_text[:-1]

imgpath='Gman.png'
encode_message(imgpath, "this is a secret message", "encoded.png")
print("Decoded message:", decode_message("encoded.png"))
