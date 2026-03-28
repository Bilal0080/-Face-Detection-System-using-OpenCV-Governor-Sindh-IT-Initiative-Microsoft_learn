import requests
import json
import os
from datetime import datetime

# ===== IMPORTANT: Replace these with your actual Azure credentials =====
AZURE_ENDPOINT = "YOUR_ENDPOINT_HERE"  # e.g., "https://YOUR-RESOURCE.cognitiveservices.azure.com/"
AZURE_KEY = "YOUR_KEY_HERE"
# =====================================================================

def test_azure_connection():
    """Test if Azure connection is working"""
    print("Testing Azure Face API connection...")
    
    url = f"{AZURE_ENDPOINT}/face/v1.0/detect"
    
    headers = {
        'Ocp-Apim-Subscription-Key': AZURE_KEY,
        'Content-Type': 'application/json'
    }
    
    params = {
        'returnFaceId': 'true',
        'returnFaceAttributes': 'age,gender,smile'
    }
    
    # Sample image with faces
    body = {
        'url': 'https://raw.githubusercontent.com/Azure-Samples/cognitive-services-sample-data-files/master/ComputerVision/Images/faces.jpg'
    }
    
    try:
        response = requests.post(url, headers=headers, params=params, json=body)
        
        if response.status_code == 200:
            faces = response.json()
            print(f"✓ Connection successful!")
            print(f"✓ Found {len(faces)} face(s) in sample image")
            
            for i, face in enumerate(faces, 1):
                attributes = face.get('faceAttributes', {})
                print(f"\nFace {i}:")
                print(f"  Age: {attributes.get('age', 'N/A')}")
                print(f"  Gender: {attributes.get('gender', 'N/A')}")
                print(f"  Smile: {attributes.get('smile', 0) * 100:.1f}%")
            
            return True
        else:
            print(f"✗ Error: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"✗ Connection error: {e}")
        return False

def analyze_your_image():
    """Analyze your own image"""
    print("\n" + "="*50)
    print("Analyze Your Own Image")
    print("="*50)
    
    image_url = input("Enter image URL (with faces): ")
    
    if not image_url:
        print("No URL provided")
        return
    
    url = f"{AZURE_ENDPOINT}/face/v1.0/detect"
    
    headers = {
        'Ocp-Apim-Subscription-Key': AZURE_KEY,
        'Content-Type': 'application/json'
    }
    
    params = {
        'returnFaceId': 'true',
        'returnFaceAttributes': 'age,gender,smile,glasses,emotion,hair,makeup,accessories'
    }
    
    body = {'url': image_url}
    
    try:
        print("Analyzing image...")
        response = requests.post(url, headers=headers, params=params, json=body)
        
        if response.status_code == 200:
            faces = response.json()
            print(f"\n✓ Found {len(faces)} face(s)")
            
            for i, face in enumerate(faces, 1):
                print(f"\n{'='*40}")
                print(f"Face {i} Details:")
                print(f"{'='*40}")
                
                attributes = face.get('faceAttributes', {})
                
                # Basic info
                print(f"• Age: {attributes.get('age', 'N/A')}")
                print(f"• Gender: {attributes.get('gender', 'N/A')}")
                print(f"• Smile intensity: {attributes.get('smile', 0) * 100:.1f}%")
                print(f"• Glasses: {attributes.get('glasses', 'N/A')}")
                
                # Emotions
                emotions = attributes.get('emotion', {})
                if emotions:
                    top_emotion = max(emotions, key=emotions.get)
                    print(f"• Dominant emotion: {top_emotion}")
                
                # Hair
                hair = attributes.get('hair', {})
                if hair:
                    if hair.get('bald', False):
                        print("• Hair: Bald")
                    elif hair.get('invisible', False):
                        print("• Hair: Not visible")
                    else:
                        print(f"• Hair color: {', '.join(hair.get('hairColor', []))}")
                
                # Makeup
                makeup = attributes.get('makeup', {})
                if makeup:
                    print(f"• Makeup: Eye={makeup.get('eyeMakeup', False)}, Lip={makeup.get('lipMakeup', False)}")
                
                # Accessories
                accessories = attributes.get('accessories', [])
                if accessories:
                    print(f"• Accessories: {', '.join([a['type'] for a in accessories])}")
                
        else:
            print(f"✗ Error: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"✗ Error: {e}")

# Main execution
print("\n" + "="*50)
print("Azure Face API Test")
print("="*50)

# First check if credentials are configured
if AZURE_ENDPOINT == "YOUR_ENDPOINT_HERE" or AZURE_KEY == "YOUR_KEY_HERE":
    print("\n⚠️  Azure credentials not configured!")
    print("Please edit this file and add your:")
    print("1. AZURE_ENDPOINT")
    print("2. AZURE_KEY")
    print("\nYou can get these from Azure Portal > Your Face Resource > Keys and Endpoint")
else:
    if test_azure_connection():
        while True:
            print("\n" + "="*50)
            print("Menu:")
            print("1. Analyze another image")
            print("2. Exit")
            
            choice = input("\nEnter choice (1 or 2): ")
            
            if choice == '1':
                analyze_your_image()
            elif choice == '2':
                print("Goodbye!")
                break
            else:
                print("Invalid choice")