from __future__ import annotations #Wow cool thing, I didn't know python could import the "future"

from scripts.tiles.item import Item
from Assets import assets

class Atom(Item):
    def __init__(self, name, pos=(None, None), size=16, animation=None, belt_img=None):
        super().__init__(name, pos, size=size, animation=animation, belt_img=belt_img)

class Hydrogen(Atom):
    def __init__(self, pos=(None, None), size=16):
        super().__init__("Hydrogen", pos=pos, size=size, animation=assets["Items"]["Atoms"]["Hydrogen"], belt_img=assets["Items"]["Atoms"]["BeltHydrogen"])

class Oxygen(Atom):
    def __init__(self, pos=(None, None), size=16):
        super().__init__("Oxygen", pos=pos, size=size, animation=assets["Items"]["Atoms"]["Oxygen"], belt_img=assets["Items"]["Atoms"]["BeltOxygen"])

class Iron(Atom):
    def __init__(self, pos=(None, None), size=16):
        super().__init__("Iron", pos=pos, size=size, animation=assets["Items"]["Atoms"]["Iron"], belt_img=assets["Items"]["Atoms"]["BeltIron"])

class Molecule(Item):
    def __init__(self, name: str, formula: str, item1: Atom | Molecule | None=None, item2: Atom | Molecule | None=None, size=16, animation=None, belt_img=None, description:str="", vocab:list[str]=[]):
        super().__init__(name, size=size, animation=animation, belt_img=belt_img)
        self.formula = formula
        self.item1 = item1
        self.item2 = item2
        self.description = description
        self.vocab = vocab

    @staticmethod
    def combine(item1: Atom | Molecule, item2: Atom | Molecule) -> Molecule | None:
        if item1.name in Molecules and item2.name in Molecules[item1.name]:
            return Molecules[item1.name][item2.name]
        elif item2.name in Molecules and item1.name in Molecules[item2.name]:
            return Molecules[item2.name][item1.name]
        else:
            return None

class Dihydrogen(Molecule):
    def __init__(self):
        super().__init__("Dihydrogen", "H2", item1=Hydrogen(), item2=Hydrogen(), animation=assets["Items"]["Molecules"]["Dihydrogen"], belt_img=assets["Items"]["Molecules"]["BeltDihydrogen"],
                         description="a colorless, odorless, highly flammable diatomic gas. Comes with a warning label: Not to be used in Blimp!")

class Dioxygen(Molecule):
    def __init__(self):
        super().__init__("Dioxygen", "O2", item1=Oxygen(), item2=Oxygen(), animation=assets["Items"]["Molecules"]["Dioxygen"], belt_img=assets["Items"]["Molecules"]["BeltDioxygen"],
                         description="a colorless, odorless diatomic gas made of two bonded oxygen atoms that makes up about 21% of the earth's atmosphere")

class Hydroxyl(Molecule):
    def __init__(self):
        super().__init__("Hydroxyl", "OH", item1=Hydrogen(), item2=Oxygen(), animation=assets["Items"]["Molecules"]["Hydroxyl"], belt_img=assets["Items"]["Molecules"]["BeltHydroxyl"],
                         description="a RADICAL molecule, so rad it's highly reactive. also accepts gnarly or totally tubular", vocab=["radical"])

class Hydridoiron(Molecule):
    def __init__(self):
        super().__init__("Hydridoiron", "FeH", item1=Hydrogen(), item2=Iron(), animation=assets["Items"]["Molecules"]["Hydridoiron"], belt_img=assets["Items"]["Molecules"]["BeltHydridoiron"],
                         description="a molecule so unstable it tends to AUTOPOLYMERIZE, only found in the atmosphere of stars. also called iron hydride but hydridoiron is so much more fun to say", vocab=["autopolymerize", "polymer"])

class Wustite(Molecule):
    def __init__(self):
        super().__init__("Wustite", "FeO", item1=Oxygen(), item2=Iron(), animation=assets["Items"]["Molecules"]["Wustite"], belt_img=assets["Items"]["Molecules"]["BeltWustite"],
                         description="mineral with a cubic rock-salt crystal structure that forms in oxygen-poor environments, and its crystal lattice is naturally missing some iron atoms, so it turns up in meteorites and trapped inside deep-Earth diamonds")

class Water(Molecule):
    def __init__(self):
        super().__init__("Water", "H2O", item1=Dihydrogen(), item2=Oxygen(), animation=assets["Items"]["Molecules"]["Water"], belt_img=assets["Items"]["Molecules"]["BeltWater"],
                         description="a tasteless, odorless liquid essential for all known forms of life that covers about 71% of the earth's surface, EDIBLE", vocab=["edible"])

class HydrogenPeroxide(Molecule):
    def __init__(self):
        super().__init__("Hydrogen Peroxide", "H2O2", item1=Oxygen(), item2=Water(), animation=assets["Items"]["Molecules"]["HydrogenPeroxide"], belt_img=assets["Items"]["Molecules"]["BeltHydrogenPeroxide"],
                         description="stick an extra oxygen atom onto water and now it kills everything, used in bleach and disinfectants")

#Molecules organization: smaller atoms are first key, larger (or same size) atoms are second key, value is the molecule created by combining them
Molecules = {"Hydrogen": {"Hydrogen": Dihydrogen(), "Oxygen": Hydroxyl(), "Iron": Hydridoiron()},
            "Oxygen": {"Oxygen": Dioxygen(), "Iron": Wustite(), "Dihydrogen": Water(), "Water": HydrogenPeroxide()},
            "Dihydrogen": {"Dioxygen": HydrogenPeroxide()}              }

Vocab = {"radical": "a molecule with an unpaired electron, making it highly reactive",
         "autopolymerize": "a molecule that spontaneously reacts with itself to form a POLYMER",
         "polymer": "a large molecule composed of a repeated structure",
         "edible": "one of the only molecules that wont kill you when eatten",
}
    

    