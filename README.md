# Farming Crop Disease Detector 🌾🔬
# Crop Disease Detector

100% Offline. Built for Rural Farmers without Internet Access.

---

## The Problem

Farmers in rural India lack reliable internet access. Cloud-based crop disease apps require uploading photos to remote servers, which is impossible in low-connectivity areas.
Delayed identification of crop diseases leads to massive financial losses every season.

---

## The Solution

A lightweight, completely offline Python tool that runs on basic hardware and preprocesses leaf images to highlight disease indicators — preparing them for a local AI classification model.
No internet required. No photos uploaded anywhere. Works on low-end devices.

---

## Features

- 100% Offline — zero internet dependency
- Auto-Enhancement — boosts contrast to highlight disease spots on leaves
- Sharpness Filter — makes leaf edges and spots clearer for AI analysis
- Batch Processing — process an entire folder of images at once
- Dummy Image Creation — auto-generates test image if none provided
- Edge-Ready — designed to run on basic laptops and low-spec devices
- Privacy-First — your farm photos never leave your device

---

## Installation

Step 1: Install Python
Download from https://python.org (version 3.8 or above)

Step 2: Install dependency
```
pip install -r requirements.txt
```

Step 3: Run the tool
```
python main.py
```

---

## How to Use

**Single image:**
Place your leaf photo in the same folder as `main.py` and rename it `sample_leaf.jpg`, then run:
```
python main.py
```

The processed image will be saved as `processed_sample_leaf.jpg` in the same folder.

**Custom image name:**
Edit this line in `main.py`:
```python
preprocess_leaf_image("your_photo.jpg")
```

**Batch process a full folder:**
Uncomment this line in `main.py`:
```python
batch_process("my_crop_photos")
```

---

## Processing Pipeline

```
Input: Raw leaf photo
       |
       v
Step 1: Resize to 300x300 (standardized input)
       |
       v
Step 2: Contrast enhanced 1.8x (highlights disease spots)
       |
       v
Step 3: Sharpness enhanced 2.0x (clearer edges)
       |
       v
Output: processed_[filename].jpg (ready for AI model)
```

---

## Project Structure

```
crop-disease-detector/
|
|-- main.py              # Main preprocessing script
|-- requirements.txt     # Python dependency (Pillow)
|-- sample_leaf.jpg      # Auto-created on first run if missing
|-- README.md            # This file
```

---

## Future Scope

- Integrate a quantized local vision model (MobileNet or EfficientNet-Lite) for actual disease classification
- Add Hindi language output for farmers who cannot read English
- Build an Android APK for offline use on basic smartphones
- Add disease severity scoring (mild / moderate / severe)
- Generate a printable local report with treatment suggestions

---

## Author

Abhay Yadav
GitHub: abhayyadav9935-cmd

---

## License

MIT License — Free to use, modify, and distribute.
