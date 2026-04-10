from PIL import Image, ImageEnhance, ImageFilter
import os

OUTPUT_PREFIX = "processed_"

def preprocess_leaf_image(image_path):
    """
    Preprocesses a crop/leaf image for local AI disease detection.
    Enhances contrast and sharpness to highlight disease spots.
    No internet required. All processing done locally.
    """

    # If image not found, create a dummy green image for testing
    if not os.path.exists(image_path):
        print(f"[Note] '{image_path}' not found. Creating a dummy test image...")
        dummy = Image.new('RGB', (300, 300), color=(34, 139, 34))
        dummy.save(image_path)
        print(f"[Created] Dummy image saved as '{image_path}' for testing.\n")

    try:
        print(f"[Offline Mode] Loading image: {image_path}")
        img = Image.open(image_path).convert("RGB")

        original_size = img.size
        print(f"[Info] Original size: {original_size[0]}x{original_size[1]} px")

        # Step 1: Resize for consistent input
        img = img.resize((300, 300))
        print("[Step 1/3] Resized to 300x300 for standardized processing.")

        # Step 2: Enhance contrast to highlight disease spots
        contrast_enhancer = ImageEnhance.Contrast(img)
        img = contrast_enhancer.enhance(1.8)
        print("[Step 2/3] Contrast enhanced to highlight leaf spots.")

        # Step 3: Sharpen to make edges clearer
        sharpness_enhancer = ImageEnhance.Sharpness(img)
        img = sharpness_enhancer.enhance(2.0)
        print("[Step 3/3] Sharpness enhanced for clearer edge detection.")

        # Save processed output locally
        output_path = OUTPUT_PREFIX + image_path
        img.save(output_path)

        print(f"\n[Success] Processed image saved as: '{output_path}'")
        print("[Status] Image is ready for local AI vision model classification.")
        print("[Privacy] All processing done offline. No image uploaded anywhere.")

    except Exception as e:
        print(f"[Error] Could not process image: {e}")

def batch_process(folder_path):
    """
    Process all .jpg and .png images in a folder at once.
    Useful for farmers with multiple leaf photos.
    """
    if not os.path.exists(folder_path):
        print(f"[Error] Folder not found: {folder_path}")
        return

    images = [
        f for f in os.listdir(folder_path)
        if f.lower().endswith(('.jpg', '.jpeg', '.png'))
        and not f.startswith(OUTPUT_PREFIX)
    ]

    if not images:
        print("[Info] No images found in folder.")
        return

    print(f"[Batch Mode] Found {len(images)} image(s) to process.\n")
    for image_file in images:
        full_path = os.path.join(folder_path, image_file)
        preprocess_leaf_image(full_path)
        print("-" * 40)

if __name__ == "__main__":
    print("=" * 45)
    print("   OFFLINE CROP DISEASE DETECTOR")
    print("   Image Preprocessor v1.0")
    print("=" * 45)

    # Single image mode
    preprocess_leaf_image("sample_leaf.jpg")

    # Uncomment below to process an entire folder of images:
    # batch_process("my_crop_photos")
