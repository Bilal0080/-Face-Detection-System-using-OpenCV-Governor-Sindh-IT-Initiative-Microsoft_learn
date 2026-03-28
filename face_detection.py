import cv2
import os
import sys

print("\n" + "="*60)
print("FACE DETECTION TEST - OpenCV")
print("="*60)

# Load the face detection model
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

if face_cascade.empty():
    print("❌ ERROR: Could not load face detector")
    print("Please make sure OpenCV is properly installed")
    sys.exit(1)

print("✅ Face detector loaded successfully!")

def detect_faces_in_image(image_path):
    """Detect faces in an image file"""
    
    # Read the image
    img = cv2.imread(image_path)
    if img is None:
        print(f"❌ Could not read image: {image_path}")
        return
    
    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Detect faces
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
    
    print(f"\n📸 Found {len(faces)} face(s) in the image!")
    
    # Draw rectangles around faces
    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 3)
        cv2.putText(img, 'Face', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
    
    # Save the result
    output_path = "detected_faces.jpg"
    cv2.imwrite(output_path, img)
    print(f"💾 Result saved as: {output_path}")
    
    # Display the image
    cv2.imshow('Face Detection Result', img)
    print("\n👁️  Image window opened. Press any key to close...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def test_with_webcam():
    """Real-time face detection using webcam"""
    
    print("\n📹 Starting webcam...")
    print("Press 'q' to quit")
    print("Press 's' to save current frame")
    
    # Open webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Could not open webcam. Make sure it's connected.")
        return
    
    frame_count = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Convert to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        
        # Draw rectangles
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(frame, 'Face', (x, y-5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        
        # Display info
        cv2.putText(frame, f'Faces detected: {len(faces)}', (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(frame, "Press 'q' to quit, 's' to save", (10, frame.shape[0] - 10), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Show the frame
        cv2.imshow('Real-Time Face Detection', frame)
        
        # Handle key presses
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            filename = f"saved_frame_{frame_count}.jpg"
            cv2.imwrite(filename, frame)
            print(f"💾 Saved: {filename}")
            frame_count += 1
    
    cap.release()
    cv2.destroyAllWindows()
    print("\n✅ Webcam test completed!")

def download_sample_image():
    """Download a sample image with faces for testing"""
    
    try:
        import urllib.request
        
        print("\n📥 Downloading sample image...")
        url = "https://raw.githubusercontent.com/opencv/opencv/master/samples/data/lena.jpg"
        filename = "sample_image.jpg"
        
        urllib.request.urlretrieve(url, filename)
        print(f"✅ Downloaded: {filename}")
        return filename
        
    except Exception as e:
        print(f"⚠️  Could not download sample image: {e}")
        return None

# Main menu
while True:
    print("\n" + "="*60)
    print("SELECT TEST METHOD:")
    print("="*60)
    print("1. Test with sample image")
    print("2. Test with your own image (provide path)")
    print("3. Real-time webcam test")
    print("4. Exit")
    
    choice = input("\nEnter your choice (1-4): ")
    
    if choice == '1':
        # Try sample image
        sample = download_sample_image()
        if sample:
            detect_faces_in_image(sample)
        else:
            print("❌ Could not test with sample image")
            
    elif choice == '2':
        # Custom image
        path = input("Enter the full path to your image: ").strip()
        if path:
            detect_faces_in_image(path)
        else:
            print("❌ No path provided")
            
    elif choice == '3':
        test_with_webcam()
        
    elif choice == '4':
        print("\n👋 Goodbye! Keep learning with Governor Sindh IT Initiative!")
        break
        
    else:
        print("❌ Invalid choice. Please enter 1, 2, 3, or 4")