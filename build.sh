#!/usr/bin/env bash
set -o errexit

pip install --upgrade pip
pip install -r requirements.txt

# mtcnn declares opencv-python as a dependency, which pulls GUI/libGL bindings
# that fail on headless Linux servers. Ensure only opencv-python-headless is active.
pip uninstall -y opencv-python opencv-contrib-python || true
pip install --force-reinstall --no-deps opencv-python-headless==4.9.0.80
