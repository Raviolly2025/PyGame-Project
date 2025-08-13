# models.py
# Game objects: Student and Button classes
# Defines the interactive elements used in the "Who Will Answer?" game.

import pygame
from constants import *

class Student:
    """
    Represents a student selectable in the main menu.
    Each student has a name, position, and a visual avatar.
    """
    def __init__(self, name, x, y):
        """
        Initialize a Student.
        
        Args:
            name (str): The student's name (e.g., "Amina")
            x (int): X-coordinate for drawing
            y (int): Y-coordinate for drawing
        """
        self.name = name
        self.x = x
        self.y = y
        # Clickable area (hitbox)
        self.rect = pygame.Rect(x, y, 100, 150)

    def draw(self):
        """
        Draw the student on the screen with their profile picture and name.
        Falls back to a colored rectangle if the image fails to load.
        """
        # Try to load and draw the profile image
        try:
            profile_img = pygame.image.load("sprites/user_profile.png")
            profile_img = pygame.transform.scale(profile_img, (80, 80))  # Resize to fit
            screen.blit(profile_img, (self.x + 10, self.y))
        except pygame.error as e:
            # Fallback: draw a gray rectangle if image is missing
            print(f"Warning: Could not load image for {self.name}: {e}")
            pygame.draw.rect(screen, GRAY, (self.x + 10, self.y, 80, 80))
            pygame.draw.rect(screen, BLACK, (self.x + 10, self.y, 80, 80), 2)

        # Draw the student's name below the image
        name_text = font_small.render(self.name, True, BLACK)
        text_rect = name_text.get_rect(center=(self.x + 50, self.y + 120))  # Centered under image
        screen.blit(name_text, text_rect)


class Button:
    """
    A reusable UI button that can display an image or text.
    Can be clicked to trigger actions in the game.
    """
    def __init__(self, x, y, width, height, image_path=None, text=None):
        """
        Initialize a Button.
        
        Args:
            x (int): X-coordinate
            y (int): Y-coordinate
            width (int): Button width
            height (int): Button height
            image_path (str, optional): Path to image file (e.g., "sprites/back.png")
            text (str, optional): Text to display if no image is used
        """
        self.rect = pygame.Rect(x, y, width, height)
        self.image_path = image_path
        self.text = text
        self.image = None  # Will hold the loaded and scaled image

        # Load and scale the image if provided
        if image_path:
            try:
                self.image = pygame.image.load(image_path)
                self.image = pygame.transform.scale(self.image, (width, height))
            except pygame.error as e:
                print(f"Warning: Could not load button image {image_path}: {e}")
                self.image = None  # Fall back to text or plain button

    def draw(self):
        """
        Draw the button on the screen.
        - If an image is available, draw it.
        - Otherwise, draw a gray rectangle with optional text.
        """
        if self.image:
            # Draw the image
            screen.blit(self.image, self.rect.topleft)
        else:
            # Draw a plain button with border
            pygame.draw.rect(screen, GRAY, self.rect)           # Background
            pygame.draw.rect(screen, BLACK, self.rect, 2)       # Border

            # Draw text in the center if provided
            if self.text:
                text_surface = font_medium.render(self.text, True, BLACK)
                text_rect = text_surface.get_rect(center=self.rect.center)
                screen.blit(text_surface, text_rect)

    def is_clicked(self, pos):
        """
        Check if the button was clicked.
        
        Args:
            pos (tuple): Mouse position (x, y)
            
        Returns:
            bool: True if the button was clicked
        """
        return self.rect.collidepoint(pos)