import pygame

from constants import Constants
from Assets import assets
from scripts.sprites import load_image, load_tile_sheet

#default letter width = 4px, letter height always 6px
irregular_letters = {"1":3, "7":5, "-":3, "I":3, "M": 5, "Q":5, "T":5, "W":7, "X":3, "Y":5, "R": 5, ",":3, "'":3, ".":1, "%":7, ";":3, "i":1, "j":2, "l":2, "m":5, "q":5, "s":3, "t":3, "w":7, "x":3, "y":5, "(": 2, ")": 2, "+": 3, "—":5, "?":3, "!":1}

class Text:
    letters: dict[str, pygame.Surface | None] = {"0":None, "1":None, "2":None, "3":None, "4":None, "5":None, "6":None, "7":None, "8":None, "9":None, "-":None, ",": None, "'": None, ".":None, "%":None, ";":None, "(": None, ")": None, "+": None, "—":None, "/":None, "?":None, "!": None}

    def __init__(self):
        self.letter_gap = Constants.letter_gap
        self.letter_width = Constants.letter_width
        
    def text_length(self, text) -> int:
        text_length = 0
        for letter in text:
            text_length += self.letter_gap
            if letter in irregular_letters:
                text_length += irregular_letters[letter]
            else:
                text_length += self.letter_width
        return text_length

    def paragraph_render(self, text:str, size: int, surface :pygame.Surface | None = None, pose: tuple[int, int] = (0, 0)) -> int:
        lines = []
        self.paragraph_recursion(text, lines, size)
        count = 0
        for idx in range(0, len(lines)):
            if surface != None:
                self.render(lines[idx], surface, (pose[0], pose[1] + (7 + self.letter_gap) * idx))
            count = idx
        return count + 1
        
    def paragraph_recursion(self, text, lines, size):
        last_space = 0
        for idx in range(0, len(text)):
            if text[idx] == " " or idx == len(text)-1:
                if (self.text_length(text[:idx]) > size):
                    lines.append(text[:last_space])
                    self.paragraph_recursion(text[last_space:], lines, size)
                    return
                else:
                    last_space = idx
        lines.append(text)

    def box_render(self, text, surface, pose=(0,0), offset=(1, 1), color=(62, 185, 133), size=1):
        box = pygame.Surface(((self.text_length(text)+1)*size, 8*size))
        box.fill(color)
        self.render(text, box, (offset[0] * size, offset[1] * size), size=size)
        surface.blit(box, pose)

    def render(self, text: str, surface: pygame.Surface, pose: tuple[int, int], size=1, formula=False):
        #self.text.box_render("the quick brown fox jumps over the lazy dog", surface, (0, 0))
        x = pose[0]
        y = pose[1]
        for letter in text:
            if letter != " ":
                if size != 1:
                    m_surface = pygame.transform.scale_by(Text.letters[letter], size) # type: ignore
                else:
                    m_surface = Text.letters[letter]
                surface.blit(m_surface, (x, (y + 4) if (formula and letter in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]) else y)) # type: ignore
            x += self.letter_gap * size
            if letter in irregular_letters:
                x += irregular_letters[letter] * size
            else:
                x += self.letter_width * size

    @staticmethod
    def load_alphabet():
        for letter in Text.letters:
            Text.letters[letter] = assets["UI"]["Font"][letter]

        for letter in ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]:
            Text.letters[letter] = load_image(f'UI/font/upper/{letter}.png')

        for letter in ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]:
            Text.letters[letter] = load_image(f'UI/font/lower/{letter}.png')