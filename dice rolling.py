import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen Settings
WIDTH, HEIGHT = 600, 450
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pygame Dice Roller")

# Colors (RGB)
BG_COLOR = (34, 40, 49)       # Dark slate background
DICE_COLOR = (238, 238, 238)  # Off-white dice
PIP_COLOR = (34, 40, 49)      # Dark pips (dots)
BTN_COLOR = (0, 173, 181)     # Teal button
BTN_HOVER = (0, 200, 210)
TEXT_COLOR = (255, 255, 255)

# Fonts
title_font = pygame.font.SysFont("arial", 32, bold=True)
btn_font = pygame.font.SysFont("arial", 24, bold=True)
info_font = pygame.font.SysFont("arial", 18)

# Dice & Button Geometry
DICE_SIZE = 160
dice_rect = pygame.Rect((WIDTH - DICE_SIZE) // 2, 110, DICE_SIZE, DICE_SIZE)
button_rect = pygame.Rect((WIDTH - 180) // 2, 320, 180, 50)


def draw_dice(surface, number, rect):
    """Draws the rounded dice square and the corresponding pips (dots)."""
    # Draw dice body
    pygame.draw.rect(surface, DICE_COLOR, rect, border_radius=24)

    # Calculate grid positions inside the dice for pips
    cx, cy = rect.centerx, rect.centery
    offset = 42
    left, right = cx - offset, cx + offset
    top, bottom = cy - offset, cy + offset
    pip_radius = 14

    # Map each dice number (1-6) to pip coordinates
    pip_positions = {
        1: [(cx, cy)],
        2: [(left, top), (right, bottom)],
        3: [(left, top), (cx, cy), (right, bottom)],
        4: [(left, top), (right, top), (left, bottom), (right, bottom)],
        5: [(left, top), (right, top), (cx, cy), (left, bottom), (right, bottom)],
        6: [(left, top), (right, top), (left, cy), (right, cy), (left, bottom), (right, bottom)],
    }

    for pos in pip_positions[number]:
        pygame.draw.circle(surface, PIP_COLOR, pos, pip_radius)


def main():
    clock = pygame.time.Clock()
    current_value = random.randint(1, 6)
    rolling = False
    roll_frames = 0

    while True:
        mouse_pos = pygame.mouse.get_pos()

        # Event Handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Trigger roll on mouse click or Spacebar
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if button_rect.collidepoint(mouse_pos) and not rolling:
                    rolling = True
                    roll_frames = 18  # Duration of roll animation

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not rolling:
                    rolling = True
                    roll_frames = 18

        # Update Roll Animation
        if rolling:
            current_value = random.randint(1, 6)
            roll_frames -= 1
            if roll_frames <= 0:
                rolling = False

        # Drawing
        screen.fill(BG_COLOR)

        # Title Text
        title_surf = title_font.render(f"Rolled: {current_value}", True, TEXT_COLOR)
        screen.blit(title_surf, ((WIDTH - title_surf.get_width()) // 2, 40))

        # Draw Dice (slight shake effect while rolling)
        draw_rect = dice_rect.copy()
        if rolling:
            draw_rect.x += random.randint(-6, 6)
            draw_rect.y += random.randint(-6, 6)
        draw_dice(screen, current_value, draw_rect)

        # Draw Roll Button
        btn_current_color = BTN_HOVER if button_rect.collidepoint(mouse_pos) else BTN_COLOR
        pygame.draw.rect(screen, btn_current_color, button_rect, border_radius=12)
        btn_text = btn_font.render("ROLL DICE", True, TEXT_COLOR)
        screen.blit(
            btn_text,
            (
                button_rect.centerx - btn_text.get_width() // 2,
                button_rect.centery - btn_text.get_height() // 2,
            ),
        )

        # Helper Hint
        hint_surf = info_font.render("Click button or press SPACE to roll", True, (170, 170, 170))
        screen.blit(hint_surf, ((WIDTH - hint_surf.get_width()) // 2, 395))

        pygame.display.flip()
        clock.tick(30)


if __name__ == "__main__":
    main()
