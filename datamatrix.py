from pylibdmtx.pylibdmtx import decode
from PIL import Image

# Path to your Data Matrix image
image_path = "728f43ad-461e-41a1-8ecb-6fcaf3583156.png"

# Open the image
img = Image.open(image_path)

# Decode the Data Matrix
decoded_objects = decode(img)

# Print the decoded data
if decoded_objects:
    for obj in decoded_objects:
        print("Decoded Data:", obj.data.decode("utf-8"))
else:
    print("No Data Matrix code detected.")
