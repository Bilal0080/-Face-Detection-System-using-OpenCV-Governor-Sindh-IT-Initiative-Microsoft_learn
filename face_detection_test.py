import cv2
import os

print("Face Detection Test Script")
print("=" * 40)

# Load the pre-trained face detector
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Check if cascade loaded successfully
if face_cascade.empty():
    print("Error: Could not load face detector")
    exit()

print("✓ Face detector loaded successfully")

# Option 1: Test with your webcam
def test_with_webcam():
    print("\nStarting webcam test...")
    print("Press 'q' to quit")
    
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
            
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        
        # Draw rectangles around faces
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(frame, 'Face', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        # Show number of faces
        cv2.putText(frame, f'Faces: {len(faces)}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        cv2.imshow('Face Detection Test', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()

# Option 2: Test with a sample image
def test_with_image():
    print("\nTesting with sample image...")
    
    # Download a sample image with faces
    import urllib.request
    
    sample_url = "https://raw.githubusercontent.com/opencv/opencv/master/samples/data/lena.jpg"
    image_path = "sample_image.jpg"
    
    try:
        urllib.request.urlretrieve(sample_url, image_path)
        print(f"✓ Downloaded sample image to {image_path}")
        
        img = cv2.imread(image_path)
        if img is None:
            print("Error: Could not load image")
            return
            
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        
        print(f"✓ Found {len(faces)} face(s) in the image")
        
        # Draw rectangles around faces
        for (x, y, w, h) in faces:
            cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
        
        # Save the result
        output_path = "output_with_faces.jpg"
        cv2.imwrite(output_path, img)
        print(f"✓ Result saved to {output_path}")
        
        # Display the image
        cv2.imshow('Face Detection Result', img)
        print("\nPress any key to close the image window...")
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
        # Clean up
        os.remove(image_path)
        
    except Exception as e:
        print(f"Error: {e}")

# Main menu
print("\nChoose test option:")
print("1. Test with webcam (real-time)")
print("2. Test with sample image")
print("3. Exit")

choice = input("\nEnter your choice (1, 2, or 3): ")

if choice == '1':
    test_with_webcam()
elif choice == '2':
    test_with_image()
else:
    print("Exiting...")