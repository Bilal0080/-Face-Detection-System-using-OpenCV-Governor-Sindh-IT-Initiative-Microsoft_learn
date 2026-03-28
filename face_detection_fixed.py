import cv2
import os
import sys
import urllib.request

print("\n" + "="*60)
print("FACE DETECTION TEST - OpenCV (Fixed Version)")
print("="*60)

# Load the face detection model
cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
face_cascade = cv2.CascadeClassifier(cascade_path)

if face_cascade.empty():
    print(f"❌ ERROR: Could not load face detector from {cascade_path}")
    sys.exit(1)

print("✅ Face detector loaded successfully!")

def detect_faces_in_image(image_path):
    """Detect faces in an image file"""
    try:
        # Read the image
        img = cv2.imread(image_path)
        if img is None:
            print(f"❌ Could not read image: {image_path}")
            return
        
        print(f"📸 Processing image: {image_path}")
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
        
        print(f"\n✅ Found {len(faces)} face(s) in the image!")
        
        if len(faces) > 0:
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
        else:
            print("😕 No faces detected in this image. Try another image with clear faces.")
            
    except Exception as e:
        print(f"❌ Error processing image: {e}")

def test_with_webcam():
    """Real-time face detection using webcam with better error handling"""
    
    print("\n📹 Initializing webcam...")
    
    # Try different camera indices
    camera_index = 0
    cap = None
    
    # Try camera indices 0, 1, 2
    for i in range(3):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            camera_index = i
            print(f"✅ Webcam found at index {i}")
            break
        else:
            cap = None
    
    if cap is None or not cap.isOpened():
        print("❌ Could not open webcam.")
        print("   Make sure:")
        print("   1. Your webcam is connected")
        print("   2. No other app is using the camera")
        print("   3. You have granted camera permissions")
        return
    
    print("\n📹 Webcam started successfully!")
    print("Controls:")
    print("  • Press 'q' to quit")
    print("  • Press 's' to save current frame")
    print("  • Press 'd' to toggle debug info")
    print("\n🎯 Look at the camera to test face detection!")
    
    frame_count = 0
    show_debug = True
    
    while True:
        try:
            ret, frame = cap.read()
            if not ret or frame is None:
                print("⚠️  Failed to grab frame")
                break
            
            # Convert to grayscale
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = face_cascade.detectMultiScale(gray, 1.1, 4, minSize=(30, 30))
            
            # Draw rectangles and info
            if len(faces) > 0:
                for (x, y, w, h) in faces:
                    # Draw rectangle
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                    # Add label
                    cv2.putText(frame, 'Face', (x, y-5), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
            
            # Display info (using simple string to avoid formatting issues)
            info_text = f"Faces: {len(faces)}"
            cv2.putText(frame, info_text, (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            controls_text = "Press q=quit, s=save, d=debug"
            cv2.putText(frame, controls_text, (10, frame.shape[0] - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Show frame count in debug mode
            if show_debug:
                debug_text = f"Frame: {frame_count}"
                cv2.putText(frame, debug_text, (frame.shape[1] - 120, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
            
            # Show the frame
            cv2.imshow('Real-Time Face Detection', frame)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                print("\n👋 Quitting webcam...")
                break
            elif key == ord('s'):
                filename = f"saved_frame_{frame_count}.jpg"
                cv2.imwrite(filename, frame)
                print(f"💾 Saved: {filename}")
                frame_count += 1
            elif key == ord('d'):
                show_debug = not show_debug
                print(f"Debug mode: {'ON' if show_debug else 'OFF'}")
                
        except Exception as e:
            print(f"⚠️  Error in webcam loop: {e}")
            break
    
    cap.release()
    cv2.destroyAllWindows()
    print("\n✅ Webcam test completed!")

def download_sample_image():
    """Download a sample image for testing"""
    
    try:
        print("\n📥 Downloading sample image...")
        url = "https://raw.githubusercontent.com/opencv/opencv/master/samples/data/lena.jpg"
        filename = "sample_image.jpg"
        
        urllib.request.urlretrieve(url, filename)
        print(f"✅ Downloaded: {filename}")
        return filename
        
    except Exception as e:
        print(f"⚠️  Could not download sample image: {e}")
        return None

def create_test_image():
    """Create a simple test image if download fails"""
    try:
        import numpy as np
        print("\n🎨 Creating test image...")
        
        # Create a blank image
        img = np.zeros((500, 500, 3), dtype=np.uint8)
        img[:] = (255, 255, 255)  # White background
        
        # Draw a simple face (circle and eyes)
        cv2.circle(img, (250, 250), 100, (0, 0, 0), 2)  # Face outline
        cv2.circle(img, (200, 220), 10, (0, 0, 0), -1)  # Left eye
        cv2.circle(img, (300, 220), 10, (0, 0, 0), -1)  # Right eye
        cv2.ellipse(img, (250, 300), (40, 20), 0, 0, 180, (0, 0, 0), 2)  # Smile
        
        filename = "test_face.jpg"
        cv2.imwrite(filename, img)
        print(f"✅ Created test image: {filename}")
        return filename
        
    except Exception as e:
        print(f"⚠️  Could not create test image: {e}")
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
    
    choice = input("\nEnter your choice (1-4): ").strip()
    
    if choice == '1':
        # Try sample image
        sample = download_sample_image()
        if not sample:
            sample = create_test_image()
        
        if sample:
            detect_faces_in_image(sample)
        else:
            print("❌ Could not get any test image")
            
    elif choice == '2':
        # Custom image
        path = input("Enter the full path to your image: ").strip()
        if path and os.path.exists(path):
            detect_faces_in_image(path)
        else:
            print("❌ File not found or invalid path")
            
    elif choice == '3':
        test_with_webcam()
        
    elif choice == '4':
        print("\n👋 Thank you for testing!")
        print("🎓 Keep learning with Governor Sindh IT Initiative!")
        print("🙏 Special thanks to Kamran Khan Tessori, Daniyal Nagori, Sir Zia Khan,")
        print("   Sir Ameen Alam, Miss Mehak Alamgir, Miss Syeda Shanzey,")
        print("   Subhan Kaladi, Asharab Ali, and Muhammad Bilal!")
        break
        
    else:
        print("❌ Invalid choice. Please enter 1, 2, 3, or 4")