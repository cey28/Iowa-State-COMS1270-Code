# Name: Ceylin Telli

# Date: July 30, 2025
# Lab #10 - chimpRefactor
# Description: Refactored the chimp.py game using OOP principles and UML-based structure.

import os
import pygame
import sys

# Entity Base Class


class Entity(pygame.sprite.Sprite):
    def __init__(self, image_name, colorkey=None, scale=1.0, data_dir=""):
        super().__init__()
        fullname = os.path.join(data_dir, image_name)
        try:
            image = pygame.image.load(fullname)
        except pygame.error as message:
            print(f"Cannot load image: {fullname}")
            raise SystemExit(message)

        image = image.convert()
        if colorkey is not None:
            if colorkey == -1:
                colorkey = image.get_at((0, 0))
            image.set_colorkey(colorkey, pygame.RLEACCEL)

        if scale != 1.0:
            size = image.get_size()
            image = pygame.transform.scale(
                image, (int(size[0]*scale), int(size[1]*scale)))

        self.image = image
        self.rect = self.image.get_rect()
        self.area = self.rect.copy()

# NoneSound Class


class NoneSound:
    def play(self): pass

# Load Sound with Fallback


def load_sound(name, data_dir):
    fullname = os.path.join(data_dir, name)
    try:
        sound = pygame.mixer.Sound(fullname)
        return sound
    except pygame.error:
        print(f"Warning: unable to load sound: {fullname}")
        return NoneSound()


# Fist Class
class Fist(Entity):
    def __init__(self, data_dir):
        super().__init__("fist.png", -1, 1.0, data_dir)
        self.punching = False

    def update(self):
        pos = pygame.mouse.get_pos()
        self.rect.midtop = pos
        if self.punching:
            self.rect.move_ip(5, 10)

    def punch(self, target):
        if not self.punching:
            self.punching = True
            hitbox = self.rect.inflate(-5, -5)
            return hitbox.colliderect(target.rect)
        return False

    def unpunch(self):
        self.punching = False

# Chimp Class


class Chimp(Entity):
    def __init__(self, data_dir):
        super().__init__("chimp.png", -1, 1.0, data_dir)
        self.rect.topleft = 10, 10
        self.move = 9
        self.dizzy = False

    def update(self):
        if self.dizzy:
            self._spin()
        else:
            self._walk()

    def _walk(self):
        newpos = self.rect.move((self.move, 0))
        if not self.area.contains(newpos):
            self.move = -self.move
            newpos = self.rect.move((self.move, 0))
            self.image = pygame.transform.flip(self.image, 1, 0)
        self.rect = newpos

    def _spin(self):
        center = self.rect.center
        self.angle = (getattr(self, "angle", 0) + 12) % 360
        self.image = pygame.transform.rotate(self.original_image, self.angle)
        self.rect = self.image.get_rect(center=center)

    def punched(self):
        if not self.dizzy:
            self.dizzy = True
            self.original_image = self.image
            self.angle = 0

# Main Game Logic


def main():
    pygame.init()
    if not pygame.font:
        print("Warning, fonts disabled")
    if not pygame.mixer:
        print("Warning, sound disabled")

    main_dir = os.path.split(os.path.abspath(__file__))[0]
    data_dir = os.path.join(main_dir, "data")

    screen = pygame.display.set_mode((468, 60))
    pygame.display.set_caption("Pygame Refactor Chimp")

    background = pygame.Surface(screen.get_size()).convert()
    background.fill((250, 250, 250))

    if pygame.font:
        font = pygame.font.Font(None, 36)
        text = font.render("Pummel The Chimp, And Win $$$!",
                           True, (10, 10, 10))
        textpos = text.get_rect(centerx=background.get_width()/2)
        background.blit(text, textpos)

    screen.blit(background, (0, 0))
    pygame.display.flip()

    whiff_sound = load_sound("whiff.wav", data_dir)
    punch_sound = load_sound("punch.wav", data_dir)

    chimp = Chimp(data_dir)
    fist = Fist(data_dir)
    allsprites = pygame.sprite.RenderPlain((fist, chimp))
    clock = pygame.time.Clock()

    while True:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if fist.punch(chimp):
                    punch_sound.play()
                    chimp.punched()
                else:
                    whiff_sound.play()
            elif event.type == pygame.MOUSEBUTTONUP:
                fist.unpunch()

        allsprites.update()
        screen.blit(background, (0, 0))
        allsprites.draw(screen)
        pygame.display.flip()


if __name__ == "__main__":
    main()
