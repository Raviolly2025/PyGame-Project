# main.py
# Math Quiz Game: "Who Will Answer?"
# A simple Pygame-based math quiz game with student selection and score tracking.

import pygame
import sys
from database import *
from models import *
from constants import *

# Game state: main_menu, student_select, playing, results
state = "main_menu"

# List of students with Azerbaijani names
students = [
    Student("Amina", 100, 200),
    Student("Elvin", 250, 200),
    Student("Kamran", 400, 200),
    Student("Leyla", 550, 200),
    Student("Tural", 700, 200),
    Student("Gunel", 850, 200)
]

# Currently selected student
selected_student = None

# UI buttons
back_button = Button(20, 20, 50, 50, "sprites/back.png")  # Back arrow icon
play_button = Button(SCREEN_WIDTH // 2 - 75, SCREEN_HEIGHT // 2 - 25, 150, 150, "sprites/question.png")  # Play button
continue_button = Button(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 100, 200, 50, text="Continue")  # Continue to main menu

# Game variables
score = 0
time_left = 60
start_time = None
input_text = ""
question, correct_answer = generate_question()  # Generate the first question


def update():
    """
    Update game logic each frame.
    Handles countdown timer and game state transition when time runs out.
    """
    global state, time_left
    if state == "playing":
        if start_time:
            # Calculate elapsed time in seconds
            elapsed_time = (pygame.time.get_ticks() - start_time) // 1000
            time_left = max(0, 60 - elapsed_time)
            # When time is up, save result and go to results screen
            if time_left <= 0:
                save_result(selected_student, score)
                state = "results"


def draw_main_menu():
    """
    Draw the main menu screen.
    Shows the game title and clickable student avatars.
    """
    # Title text
    title = font_large.render("Who Will Answer?", True, BLACK)
    title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
    screen.blit(title, title_rect)

    # Draw all students
    for student in students:
        student.draw()


def draw_student_select():
    """
    Draw the student selection screen.
    Shows the selected student's name and profile, with a Play button.
    """
    # Back button
    back_button.draw()

    # Show selected student info
    if selected_student:
        # Student name (top-right)
        name_text = font_medium.render(selected_student.name, True, BLACK)
        screen.blit(name_text, (SCREEN_WIDTH - 200, 30))

        # Profile picture
        try:
            profile_img = pygame.image.load("sprites/user_profile.png")
            profile_img = pygame.transform.scale(profile_img, (60, 60))
            screen.blit(profile_img, (SCREEN_WIDTH - 270, 20))
        except pygame.error:
            # Fallback: draw a gray rectangle if image fails to load
            pygame.draw.rect(screen, GRAY, (SCREEN_WIDTH - 270, 20, 60, 60))
            pygame.draw.rect(screen, BLACK, (SCREEN_WIDTH - 270, 20, 60, 60), 2)

    # Play button in center
    play_button.draw()


def draw_playing():
    """
    Draw the gameplay screen.
    Shows timer, score, math question, input box, and hint.
    """
    # Timer
    timer_text = font_medium.render(f"Time: {time_left} sec", True, BLACK)
    screen.blit(timer_text, (20, 20))

    # Score
    score_text = font_medium.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (20, 60))

    # Question
    question_text = font_large.render(question, True, BLACK)
    question_rect = question_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
    screen.blit(question_text, question_rect)

    # Input box
    input_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2, 200, 50)
    pygame.draw.rect(screen, WHITE, input_rect)
    pygame.draw.rect(screen, BLACK, input_rect, 2)

    # Render current input text
    input_surface = font_medium.render(input_text, True, BLACK)
    text_rect = input_surface.get_rect(center=input_rect.center)
    screen.blit(input_surface, text_rect)

    # Hint
    hint_text = font_small.render("Enter answer and press Enter", True, BLACK)
    hint_rect = hint_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 70))
    screen.blit(hint_text, hint_rect)


def draw_results():
    """
    Draw the results screen.
    Shows leaderboard with top 10 scores and a Continue button.
    """
    # Title
    title = font_large.render("Results", True, BLACK)
    title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 50))
    screen.blit(title, title_rect)

    # Get top 10 results from database
    leaderboard = get_leaderboard()

    # Table headers
    header_name = font_medium.render("Name", True, BLACK)
    header_score = font_medium.render("Score", True, BLACK)
    screen.blit(header_name, (SCREEN_WIDTH // 2 - 150, 120))
    screen.blit(header_score, (SCREEN_WIDTH // 2 + 50, 120))

    # Separator line
    pygame.draw.line(screen, BLACK, (SCREEN_WIDTH // 2 - 200, 160), (SCREEN_WIDTH // 2 + 200, 160), 2)

    # Leaderboard entries
    for i, (name, score) in enumerate(leaderboard):
        if i >= 10:  # Limit to top 10
            break
        name_surface = font_small.render(name, True, BLACK)
        score_surface = font_small.render(str(score), True, BLACK)
        screen.blit(name_surface, (SCREEN_WIDTH // 2 - 150, 180 + i * 30))
        screen.blit(score_surface, (SCREEN_WIDTH // 2 + 70, 180 + i * 30))

    # Continue button
    continue_button.draw()


# ==============================
# Main Game Loop
# ==============================
running = True
while running:
    # Fill screen with white background
    screen.fill(WHITE)

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if state == "main_menu":
                # Check if any student is clicked
                for student in students:
                    if student.rect.collidepoint(event.pos):
                        selected_student = student
                        state = "student_select"
                        break

            elif state == "student_select":
                if back_button.is_clicked(event.pos):
                    state = "main_menu"
                elif play_button.is_clicked(event.pos):
                    # Start game
                    state = "playing"
                    score = 0
                    time_left = 60
                    input_text = ""
                    start_time = pygame.time.get_ticks()
                    question, correct_answer = generate_question()  # New question

            elif state == "results":
                if continue_button.is_clicked(event.pos):
                    state = "main_menu"

        elif state == "playing" and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                # Submit answer
                try:
                    user_answer = int(input_text)
                    if user_answer == correct_answer:
                        score += 1
                except ValueError:
                    pass  # Ignore invalid input
                # Reset input and generate new question
                input_text = ""
                question, correct_answer = generate_question()

            elif event.key == pygame.K_BACKSPACE:
                input_text = input_text[:-1]  # Remove last character

            else:
                # Allow digits and negative sign at start
                if event.unicode.isdigit():
                    input_text += event.unicode
                elif event.unicode == '-' and len(input_text) == 0:
                    input_text += event.unicode

    # Draw current screen based on game state
    if state == "main_menu":
        draw_main_menu()
    elif state == "student_select":
        draw_student_select()
    elif state == "playing":
        draw_playing()
    elif state == "results":
        draw_results()

    # Update game logic
    update()

    # 🚀 IMPORTANT: Update the display!
    pygame.display.flip()

    # Control frame rate (60 FPS)
    clock.tick(60)

# ==============================
# Cleanup and Exit
# ==============================
conn.close()  # Close database connection
pygame.quit()  # Quit Pygame
sys.exit()     # Exit program