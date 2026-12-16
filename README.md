# Computer Vision Lab

Two ways to count what a camera sees: separate objects in a still image with classical OpenCV, or count fingers in a webcam feed using MediaPipe landmarks and vector geometry.

![Python](https://img.shields.io/badge/Built_with-Python-3776AB?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/Image_processing-OpenCV-5C3EE8?logo=opencv&logoColor=white)
![MediaPipe](https://img.shields.io/badge/Hand_landmarks-MediaPipe-00796B)
![License](https://img.shields.io/badge/License-MIT-156789)

| Demo | What it shows | Input |
| --- | --- | --- |
| [Image Segmentation](image-suite/README.md) | Compare six classical methods, or count objects and split touching shapes with watershed. Export the comparison panels as a PNG. | An image file |
| [Hand Gesture Counter](hand-gestures/README.md) | Count raised fingers using the direction of each finger relative to the palm, rather than its vertical position on screen. | A webcam |

## Preview

![Synthetic shapes shown as the original image, detected colors, and individual masks](docs/segmentation-sample.png)

The bundled sample is synthetic. It uses no personal photos or webcam footage.

## Run one demo

Each folder has its own requirements and setup instructions. You can use the image tools without installing MediaPipe or granting camera access. The hand demo downloads a landmark model on first run unless you give it a local model path.

- **Image demo:** In `image-suite`, create a virtual environment and install `requirements.txt`. Try `python cv_suite.py sample-synthetic.png --mode hsv --save result.png`.
- **Hand demo:** In `hand-gestures`, use a separate virtual environment and install its `requirements.txt`. Try `python hand_tracker.py`. Press **D** to toggle the landmark overlay or **Q** to quit.

## How they work

- **Image segmentation:** OpenCV builds the masks and separates objects. Matplotlib renders the comparison panels. No model weights are needed.
- **Finger counting:** MediaPipe finds the hand landmarks; the Python counting logic measures finger direction in the hand's coordinate frame. It handles in-plane rotation, but a finger pointing toward the camera can still be misread.

## Tests and credits

Run `python test_cv_suite.py` from `image-suite` to test the image pipelines on synthetic shapes. Run `python test_finger_count.py` from `hand-gestures` to test the counting logic on synthetic landmarks without a webcam or MediaPipe.

Joshua Adia built the image suite. The hand counter was built with Gwen Alyzza M. Peregrino. Both components are MIT-licensed; the original copyright and license files remain in their folders.