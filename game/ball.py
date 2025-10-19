import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height, game_engine):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])
        self.game_engine = game_engine

    def move(self):
        self.x += self.velocity_x
        self.y += self.velocity_y

        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1
            pygame.mixer.Sound.play(self.game_engine.wall_sound)

    def check_collision(self, player, ai):
        ball_rect = self.rect()
        player_rect = player.rect()
        ai_rect = ai.rect()

        if ball_rect.colliderect(player_rect):
            self.x = player_rect.left - self.width if self.velocity_x > 0 else player_rect.right
            self.velocity_x *= -1
            pygame.mixer.Sound.play(self.game_engine.paddle_sound)

        elif ball_rect.colliderect(ai_rect):
            self.x = ai_rect.right if self.velocity_x < 0 else ai_rect.left - self.width
            self.velocity_x *= -1
            pygame.mixer.Sound.play(self.game_engine.paddle_sound)

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
