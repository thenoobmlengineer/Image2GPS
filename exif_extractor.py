from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS

def convert_to_decimal_degrees(value):
    """
    Convert GPS coordinates from degrees, minutes, seconds format
    to decimal degrees.
    """
    d = float(value[0])        # degrees
    m = float(value[1])        # minutes
    s = float(value[2])        # seconds
    return d + (m / 60.0) + (s / 3600.0)


def get_decimal_coordinates(gps_info):
    """
    Extract latitude and longitude in decimal format from GPSInfo dictionary.
    Returns (lat, lon) or None if not present.
    """
    if not gps_info:
        return None

    lat = None
    lon = None

    # Latitude
    if 'GPSLatitude' in gps_info and 'GPSLatitudeRef' in gps_info:
        lat = convert_to_decimal_degrees(gps_info['GPSLatitude'])
        if gps_info['GPSLatitudeRef'] != 'N':
            lat = -lat

    # Longitude
    if 'GPSLongitude' in gps_info and 'GPSLongitudeRef' in gps_info:
        lon = convert_to_decimal_degrees(gps_info['GPSLongitude'])
        if gps_info['GPSLongitudeRef'] != 'E':
            lon = -lon

    if lat is not None and lon is not None:
        return lat, lon
    return None


def extract_image_metadata(image_path):
    """
    Main function: Extract and print interesting EXIF metadata + GPS location.
    """
    try:
        image = Image.open(image_path)
    except Exception as e:
        print(f"Error opening image: {e}")
        return

    # Basic image info
    print("\n" + "="*60)
    print(f"Image: {image_path}")
    print(f"Format: {image.format}")
    print(f"Size: {image.size} (width × height)")
    print(f"Mode: {image.mode}")
    print("="*60)

    # Get EXIF data
    exif_data = image._getexif()
    if not exif_data:
        print("No EXIF metadata found in this image.")
        return

    # Decode tags into human-readable form
    decoded_exif = {}
    for tag_id, value in exif_data.items():
        decoded_tag = TAGS.get(tag_id, tag_id)
        decoded_exif[decoded_tag] = value

    # Print interesting general metadata
    interesting_fields = [
        'Make', 'Model', 'DateTime', 'DateTimeOriginal', 'DateTimeDigitized',
        'Software', 'Orientation', 'XResolution', 'YResolution',
        'ExposureTime', 'FNumber', 'ISOSpeedRatings', 'FocalLength'
    ]

    print("\nGeneral Metadata:")
    for field in interesting_fields:
        if field in decoded_exif:
            value = decoded_exif[field]
            # Clean up some values for nicer display
            if isinstance(value, bytes):
                value = value.decode(errors='replace').strip('\x00')
            print(f"  {field:20}: {value}")

    # GPS handling
    if 'GPSInfo' in decoded_exif:
        gps_raw = {}
        for key in decoded_exif['GPSInfo'].keys():
            decode = GPSTAGS.get(key, key)
            gps_raw[decode] = decoded_exif['GPSInfo'][key]

        coordinates = get_decimal_coordinates(gps_raw)

        print("\nGPS Information:")
        if coordinates:
            lat, lon = coordinates
            print(f"  Latitude : {lat:.6f} ({'N' if lat >= 0 else 'S'})")
            print(f"  Longitude: {lon:.6f} ({'E' if lon >= 0 else 'W'})")
            print(f"  Google Maps link: https://maps.google.com/?q={lat},{lon}")

            # Optional: altitude if present
            if 'GPSAltitude' in gps_raw and 'GPSAltitudeRef' in gps_raw:
                alt = float(gps_raw['GPSAltitude'])
                if gps_raw['GPSAltitudeRef'] == 1:  # 1 = below sea level
                    alt = -alt
                print(f"  Altitude : {alt} meters")
        else:
            print("  GPS tags present but no valid coordinates found.")

        # Show other GPS info (timestamp, etc.)
        if 'GPSDateStamp' in gps_raw:
            print(f"  GPS Date : {gps_raw['GPSDateStamp']}")
        if 'GPSTimeStamp' in gps_raw:
            print(f"  GPS Time : {gps_raw['GPSTimeStamp']}")
    else:
        print("\nNo GPS information found in this image.")

    print("="*60)


# ────────────────────────────────────────────────
# Usage example
# ────────────────────────────────────────────────

if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python exif_extractor.py <image_path.jpg>")
        print("Example: python exif_extractor.py photo.jpg")
        sys.exit(1)

    image_path = sys.argv[1]
    extract_image_metadata(image_path)