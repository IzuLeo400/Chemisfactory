import pygame

from scripts.constants import Constants
from Assets import assets
from scripts.sprites import load_image, load_tile_sheet

#default letter width = 4px, letter height always 6px
irregular_letters = {"1":3, "7":5, "-":3, "I":3, "M": 5, "Q":5, "T":5, "W":7, "X":3, "Y":5, "R": 5, ",":3, "'":3, ".":3}

class Text:
    letters: dict[str, pygame.Surface | None] = {"0":None, "1":None, "2":None, "3":None, "4":None, "5":None, "6":None, "7":None, "8":None, "9":None, "-":None, ",": None, "'": None, ".":None}

    def __init__(self):
        self.letter_gap = Constants.letter_gap
        self.letter_width = Constants.letter_width
        
    def text_length(self, text) -> int:
        text_length = 0
        for letter in text:
            text_length += self.letter_gap
            if letter.capitalize() in irregular_letters:
                text_length += irregular_letters[letter.capitalize()]
            else:
                text_length += self.letter_width
        return text_length

    def paragraph_render(self, text:str, surface, pose, size):
        lines = []
        self.paragraph_recursion(text, lines, size)
        for idx in range(0, len(lines)):
            self.render(lines[idx], surface, (pose[0], pose[1] + (8 + self.letter_gap) * idx))
        

    def paragraph_recursion(self, text, lines, size):
        last_space = 0
        for idx in range(0, len(text)):
            if text[idx] == " ":
                if (self.text_length(text[:idx]) > size):
                    lines.append(text[:last_space])
                    self.paragraph_recursion(text[last_space:], lines, size)
                    return
                else:
                    last_space = idx
        lines.append(text)
        


    def box_render(self, text, surface, pose):
        box = pygame.Surface((self.text_length(text)+1, 8))
        box.fill((62, 185, 133))
        self.render(text, box, (1, 1))
        surface.blit(box, pose)

    def render(self, text: str, surface: pygame.Surface, pose: tuple[int, int], size=1):
        #self.text.box_render("the quick brown fox jumps over the lazy dog", surface, (0, 0))
        x = pose[0]
        y = pose[1]
        for letter in text:
            if letter != " ":
                if size != 1:
                    m_surface = pygame.transform.scale(Text.letters[letter.capitalize()], (16*size, 16*size)) # type: ignore
                else:
                    m_surface = Text.letters[letter.capitalize()]
                surface.blit(m_surface, (x, y)) # type: ignore
            x += self.letter_gap * size
            if letter.capitalize() in irregular_letters:
                x += irregular_letters[letter.capitalize()] * size
            else:
                x += self.letter_width * size

    @staticmethod
    def load_alphabet():
        alphabet = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
        for letter in Text.letters:
            Text.letters[letter] = assets["UI"]["Font"][letter]
        for idx in range(0, 26):
            Text.letters[alphabet[idx]] = load_image(f'UI/font/{alphabet[idx]}.png')
        #pygame.image.save(Text.letters["Q"], "temp/Q.png") # type: ignore
        #pygame.image.save(Text.letters["A"], "temp/A.png") # type: ignore
        #pygame.image.save(Text.letters["D"], "temp/D.png") # type: ignore