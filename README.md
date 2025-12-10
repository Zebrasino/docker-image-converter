# Image Converter to Grayscale

This repository contains a simple Python application that converts images to grayscale using **OpenCV**.

The main purpose of this project is to demonstrate how to create a **Dockerfile** for a Python application and how to use **Docker Volumes** to process local files without installing dependencies on the host machine.

## Project Structure
* **`Dockerfile`**: Configuration file using `python:3.9-slim` as the base image.
* **`converter.py`**: The script that scans the input folder and processes images.
* **`requirements.txt`**: Dependencies list (using `opencv-python-headless` to keep the container lightweight).

## How to Run

You don't need Python installed on your machine. You only need Docker.

### Build the Image

`docker build -t image-converter .`

### WINDOWS PS:
`docker container run --rm -v ${PWD}\images\input:/images/input -v ${PWD}\images\output:/images/output converter`

### LINUX:
`docker container run --rm -v ${PWD}/images/input:/images/input -v ${PWD}/images/output:/images/output converter`
