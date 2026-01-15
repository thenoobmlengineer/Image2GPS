# EXIF Extractor

A simple Python script to extract metadata from images, with emphasis on **GPS geolocation** if present.

### What this script does

- Reads EXIF data from JPEG (and other supported image formats)
- Extracts and displays:
  - Camera make and model
  - Date/time the photo was taken
  - Exposure settings (shutter speed, aperture, ISO, focal length)
  - **GPS coordinates** (latitude/longitude in decimal format) if the image contains them
  - Google Maps link to the location (when GPS data exists)
  - Altitude (if recorded)
- Shows clean, readable output in the terminal
- Gracefully handles images with no EXIF or no GPS data

### Requirements

- Python 3.8 or higher
- Pillow library

### Setup

 -1. pip install -r requirements.txt

 -2. python exif_extractor.py path/to/your_photo.jpg