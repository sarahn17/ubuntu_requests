import requests
import os
from urllib.parse import urlparse
import uuid

def download_image(url, save_dir="downloaded_images"):
    try:
        # Fetch the image from the URL
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise error for HTTP issues

        # Ensure the save directory exists
        os.makedirs(save_dir, exist_ok=True)

        # Try to extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename, generate one
        if not filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        filepath = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image saved successfully at: {filepath}")

    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Please check your internet.")
    except requests.exceptions.Timeout:
        print("❌ Request timed out.")
    except Exception as err:
        print(f"❌ An error occurred: {err}")


if __name__ == "__main__":
    # Example usage
    image_url = input("Enter the image URL: ")
    download_image(image_url)
