# constants.py
# Game constants and utilities
# This file defines screen settings, colors, fonts, and the math question generator.

import pygame
import random

# Initialize Pygame
pygame.init()

# -----------------------------
# Screen Settings
# -----------------------------
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 700

# -----------------------------
# Color Definitions (RGB)
# -----------------------------
WHITE = (255, 255, 255)   # Background
BLACK = (0, 0, 0)         # Text, borders
GRAY = (200, 200, 200)    # Button background
GREEN = (0, 255, 0)       # Correct answer feedback (optional)
RED = (255, 0, 0)         # Incorrect answer feedback (optional)
BLUE = (0, 0, 255)        # Highlight color (e.g., for student cards)

# -----------------------------
# Create Game Window
# -----------------------------
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Who Will Answer?")  # Window title

# Clock for controlling frame rate
clock = pygame.time.Clock()

# -----------------------------
# Font Settings
# -----------------------------
# Large font for titles and questions
font_large = pygame.font.Font(None, 48)

# Medium font for buttons and labels
font_medium = pygame.font.Font(None, 36)

# Small font for hints and details
font_small = pygame.font.Font(None, 24)

# -----------------------------
# Game Utilities
# -----------------------------
def generate_question():
    """
    Generates a random math question with two integers and an operation (+, -, *).
    Ensures subtraction does not result in a negative number.
    
    Returns:
        tuple: (question_text: str, correct_answer: int)
    """
    # Random numbers between 1 and 20
    a = random.randint(1, 20)
    b = random.randint(1, 20)
    
    # Random operation
    operation = random.choice(['+', '-', '*'])
    
    # Calculate correct answer based on operation
    if operation == '+':
        correct_answer = a + b
    elif operation == '-':
        # Ensure non-negative result by swapping if needed
        if a < b:
            a, b = b, a  # Swap to avoid negative result
        correct_answer = a - b
    else:  # Multiplication
        correct_answer = a * b

    # Format the question string
    question = f"{a} {operation} {b} = ?"
    
    return question, correct_answer