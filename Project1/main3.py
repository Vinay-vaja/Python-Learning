import cv2

# -------- Configurable Parameters --------
source = "nature.webp"        
destination = "newImage.png"  
scale_percent = 150           

# -------- Read Image --------
src = cv2.imread(source)

# Check if image loaded correctly
if src is None:
    print(" Image not found. Check file name or path.")
    exit()

# -------- Calculate New Size --------
width = int(src.shape[1] * scale_percent / 100)
height = int(src.shape[0] * scale_percent / 100)

# -------- Resize Image --------
resized = cv2.resize(src, (width, height))

# -------- Show Image (Optional but useful on Windows) --------
cv2.imshow("Resized Image", resized)

# -------- Save Image --------
cv2.imwrite(destination, resized)

# -------- Wait & Close --------
cv2.waitKey(0)
cv2.destroyAllWindows()

print("✅ Image resized and saved successfully!")
