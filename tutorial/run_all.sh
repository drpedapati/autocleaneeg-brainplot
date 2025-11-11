#!/bin/bash
# Run all tutorial lessons in sequence

set -e  # Exit on any error

echo "=========================================="
echo "Running All Tutorial Lessons"
echo "=========================================="
echo ""

# Lesson 01
echo "--- Lesson 01: Basic Usage ---"
uv run python tutorial/01_basic_usage/lesson.py
echo ""

# Lesson 02
echo "--- Lesson 02: Real Data ---"
uv run python tutorial/02_real_data/lesson.py
echo ""

# Lesson 03
echo "--- Lesson 03: Customization ---"
uv run python tutorial/03_customization/lesson.py
echo ""

# Lesson 04
echo "--- Lesson 04: Batch Processing ---"
uv run python tutorial/04_batch_processing/lesson.py
echo ""

# Lesson 05
echo "--- Lesson 05: ML Workflows ---"
uv run python tutorial/05_ml_workflows/lesson.py
echo ""

echo "=========================================="
echo "All lessons completed successfully!"
echo "=========================================="
