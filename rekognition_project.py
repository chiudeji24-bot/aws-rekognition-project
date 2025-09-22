import boto3
import matplotlib.pyplot as plt
from PIL import Image
from io import BytesIO
import matplotlib.patches as patches

def detect_labels(photo, bucket):
    # Task 1: Create Rekognition client
    rekognition = boto3.client('rekognition')
    
    # Task 2: Use detect_labels method
    response = rekognition.detect_labels(
        Image={'S3Object': {'Bucket': bucket, 'Name': photo}},
        MaxLabels=10,
        MinConfidence=0.5
    )
    
    # Task 3: Print detected labels and confidence levels
    labels = response['Labels']
    for label in labels:
        print(f"Label: {label['Name']}, Confidence: {label['Confidence']:.2f}%")
    
    # Task 4: Load image from S3 using boto3 and PIL
    s3 = boto3.client('s3')
    image_obj = s3.get_object(Bucket=bucket, Key=photo)
    image = Image.open(BytesIO(image_obj['Body'].read()))
    
    # Task 5: Display image with bounding boxes using matplotlib
    fig, ax = plt.subplots(1)
    ax.imshow(image)
    
    # Draw bounding boxes if available
    for label in labels:
        if 'Instances' in label and label['Instances']:
            for instance in label['Instances']:
                if 'BoundingBox' in instance:
                    box = instance['BoundingBox']
                    width, height = image.size
                    left = box['Left'] * width
                    top = box['Top'] * height
                    box_width = box['Width'] * width
                    box_height = box['Height'] * height
                    rect = patches.Rectangle(
                        (left, top), box_width, box_height,
                        linewidth=2, edgecolor='r', facecolor='none'
                    )
                    ax.add_patch(rect)
                    ax.text(left, top - 10, label['Name'], color='red', fontsize=10, bbox=dict(facecolor='white', alpha=0.5))
    
    plt.axis('off')
    plt.show()
    
    return labels

# Test call (replace with your actual values)
test_labels = detect_labels('world.jpg', 'aws-rekognition-label-training')