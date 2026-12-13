# Zad 9.1
import random
import pygame

white = (255, 255, 255)
dark_blue = (20, 30, 60)
snow_color = (225, 238, 255)
star_color = (150, 195, 240)
red = (220, 60, 60)

class Snowflake(pygame.sprite.Sprite):

    def __init__(self, kolumna, x, promien, speed):
        super().__init__()
        self.kolumna = kolumna
        self.speed = speed
        rozmiar = 2 * promien
        self.image = pygame.Surface([rozmiar, rozmiar], pygame.SRCALPHA)
        pygame.draw.circle(self.image, white, (promien, promien), promien)
        pygame.draw.line(self.image, star_color, (promien, 4), (promien, rozmiar - 4), 2)
        pygame.draw.line(self.image, star_color, (4, promien), (rozmiar - 4, promien), 2)
        pygame.draw.line(self.image, star_color, (8, 8), (rozmiar - 8, rozmiar - 8), 2)
        pygame.draw.line(self.image, star_color, (8, rozmiar - 8), (rozmiar - 8, 8), 2)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = -rozmiar

    def update(self):
        self.rect.y += self.speed

class Game:

    def __init__(self):
        pygame.init()
        self.width = 600
        self.height = 480
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Padajacy snieg")
        self.font = pygame.font.Font(None, 36)
        self.big_font = pygame.font.Font(None, 54)
        self.FPS = 60
        self.clock = pygame.time.Clock()

        self.liczba_kolumn = 10
        self.kolumna_szer = self.width // self.liczba_kolumn
        self.promien = 18
        self.skok_zaspy = 60
        self.rekord = 0

        self.reset()

    def reset(self):
        self.platki = pygame.sprite.Group()
        self.zaspy = [0] * self.liczba_kolumn
        self.punkty = 0
        self.licznik = 0
        self.koniec_gry = False
        self.add_snowflake()

    def add_snowflake(self):
        kolumna = random.randint(0, self.liczba_kolumn - 1)
        x = kolumna * self.kolumna_szer + random.randint(2, self.kolumna_szer - 2 * self.promien - 2)
        speed = random.randint(1, 3)
        platek = Snowflake(kolumna, x, self.promien, speed)
        self.platki.add(platek)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
                    return False
                elif event.key == pygame.K_SPACE and self.koniec_gry:
                    self.reset()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if not self.koniec_gry:
                    for platek in self.platki.sprites():
                        if platek.rect.collidepoint(event.pos):
                            platek.kill()
                            self.punkty += 1
                            if self.punkty > self.rekord:
                                self.rekord = self.punkty
                            break
        return True

    def update(self):
        if self.koniec_gry:
            return

        self.licznik += 1
        co_ile = max(20, 50 - (self.punkty // 5) * 3)
        if self.licznik >= co_ile:
            self.add_snowflake()
            self.licznik = 0

        self.platki.update()

        for platek in self.platki.sprites():
            poziom = self.height - self.zaspy[platek.kolumna]
            if platek.rect.bottom >= poziom:
                platek.kill()
                self.zaspy[platek.kolumna] += self.skok_zaspy
                if self.zaspy[platek.kolumna] >= self.height:
                    self.zaspy[platek.kolumna] = self.height
                    self.koniec_gry = True
                    break

    def draw(self):
        self.screen.fill(dark_blue)

        for i in range(self.liczba_kolumn):
            h = self.zaspy[i]
            if h > 0:
                rect = pygame.Rect(i * self.kolumna_szer, self.height - h, self.kolumna_szer, h)
                pygame.draw.rect(self.screen, snow_color, rect)

        self.platki.draw(self.screen)

        tekst = "Punkty: {}  Rekord: {}".format(self.punkty, self.rekord)
        tekst_surf = self.font.render(tekst, True, white, dark_blue)
        self.screen.blit(tekst_surf, (10, 10))

        if self.koniec_gry:
            napis1 = self.big_font.render("Koniec gry!", True, red, dark_blue)
            napis1_rect = napis1.get_rect(center=(self.width // 2, self.height // 2 - 30))
            self.screen.blit(napis1, napis1_rect)

            napis2 = self.font.render("Wynik: {}  (Spacja - restart)".format(self.punkty), True, white, dark_blue)
            napis2_rect = napis2.get_rect(center=(self.width // 2, self.height // 2 + 20))
            self.screen.blit(napis2, napis2_rect)

        pygame.display.flip()

    def play(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(self.FPS)
        pygame.quit()

if __name__ == "__main__":
    game = Game()
    game.play()
