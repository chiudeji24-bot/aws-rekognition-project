# AWS Rekognition Image Analysis

A beginner AWS project using Amazon Rekognition to detect objects in images stored in S3, displaying labels and bounding boxes using Python.

## Features
- Connects to AWS S3 to fetch an image
- Uses Rekognition's `detect_labels` API to identify objects/scenes
- Displays labels with confidence scores (e.g., "Dog: 95.23%")
- Visualizes the image with bounding boxes using Matplotlib

## Prerequisites
- Python 3.10+
- AWS account with `AmazonRekognitionFullAccess` and `AmazonS3ReadOnlyAccess` IAM permissions
- Libraries: `boto3`, `matplotlib`, `Pillow`
- AWS CLI configured (`aws configure`)

## Setup
1. Install dependencies: `pip install boto3 matplotlib Pillow`
2. Configure AWS: `aws configure` (set Access Key, Secret Key, region e.g., `us-west-2`)
3. Upload a JPG/PNG image to an S3 bucket
4. Update the test call in `rekognition_project.py` with your bucket and image names

## Usage
Run: `python rekognition_project.py`
- Outputs labels/confidence in console
- Displays image with red bounding boxes in a Matplotlib window

## Technologies
- Python, AWS Rekognition, AWS S3, boto3, Matplotlib, PIL

## Sample Output

*(Image window shows bounding boxes around detected objects.)*

## Author
[Chi Udeji] - [Your GitHub Profile](https://github.com/chiudeji24-bot)