import cv2
import os
import sys

INPUT_FOLDER = "/images/input"
OUTPUT_FOLDER = "/images/output"

def convert_images():
    if not os.path.exists(INPUT_FOLDER) or not os.path.exists(OUTPUT_FOLDER):
        print(f"Error not find {INPUT_FOLDER} or {OUTPUT_FOLDER} in the container")
        sys.exit(1)

    print(f"Start Scanning: {INPUT_FOLDER}")

    files = [f for f in os.listdir(INPUT_FOLDER) if os.path.isfile(os.path.join(INPUT_FOLDER, f))]
    
    if not files:
        print("No File in input.")
        return

    processed_count = 0
    
    for filename in files:
        if not filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
            print(f"Skip: {filename}")
            continue

        input_path = os.path.join(INPUT_FOLDER, filename)
        output_filename = f"bw_{filename}"
        output_path = os.path.join(OUTPUT_FOLDER, output_filename)

        try:
            img = cv2.imread(input_path)
            if img is None:
                print(f"Error: {filename}")
                continue

            bw_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

            cv2.imwrite(output_path, bw_img)
            print(f"Converted with success: {filename} -> {output_filename}")
            processed_count += 1
            
        except Exception as e:
            print(f"Error during the process: {filename}: {e}")

    print(f"\nFinish! {processed_count} converted images.")

if __name__ == "__main__":
    convert_images()