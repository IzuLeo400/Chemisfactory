from __future__ import annotations #Wow cool thing, I didn't know python could import the "future"

from scripts.tiles.item import Item
from Assets import assets

class Atom(Item):
    def __init__(self, name, pos=(None, None), size=16, animation=None, belt_img=None, description:str="", vocab:list[str]=[], color=((80, 100, 40)), formula:str=""):
        super().__init__(name, size=size, animation=animation, belt_img=belt_img)
        self.description = description
        self.formula = formula
        self.vocab = vocab
        self.color = color

class Hydrogen(Atom):
    def __init__(self, pos=(None, None), size=16):
        super().__init__("Hydrogen", pos=pos, size=size, animation=assets["Items"]["Atoms"]["Hydrogen"], belt_img=assets["Items"]["Atoms"]["BeltHydrogen"],
                         description="Hydrogen is the lightest and simplest chemical element, consisting of just one proton and one electron. It is also the most abundant substance in the universe, making up roughly 75% of all normal matter and serving as the primary fuel for stars like our sun.", formula="H", color=((120, 170, 190)))

    def copy(self):
        return Hydrogen()

class Oxygen(Atom):
    def __init__(self, pos=(None, None), size=16):
        super().__init__("Oxygen", pos=pos, size=size, animation=assets["Items"]["Atoms"]["Oxygen"], belt_img=assets["Items"]["Atoms"]["BeltOxygen"],
                         description="Oxygen is a highly reactive nonmetal gas that is essential for the respiration of almost all living organisms on Earth. Interestingly, liquid and solid oxygen are actually a pale blue color, even though the gas itself is completely invisible to the human eye.", formula="O", color=((200, 150, 200)))

    def copy(self):
        return Oxygen()

class Iron(Atom):
    def __init__(self, pos=(None, None), size=16):
        super().__init__("Iron", pos=pos, size=size, animation=assets["Items"]["Atoms"]["Iron"], belt_img=assets["Items"]["Atoms"]["BeltIron"],
                         description="Iron is a strong, lustrous metal that is the most widely used of all metals, primarily to make steel for construction and manufacturing. It is also the heaviest element produced by normal nuclear fusion inside massive stars, meaning all the iron in your blood was forged in the hearts of dying stars.", formula="Fe")

    def copy(self):
        return Iron()

class Molecule(Item):
    created_molecules = []

    def __init__(self, name: str, formula: str, item1: Atom | Molecule | None=None, item2: Atom | Molecule | None=None, size=16, animation=None, belt_img=None, description:str="", vocab:list[str]=[], color=((80, 100, 40))):
        super().__init__(name, size=size, animation=animation, belt_img=belt_img)
        self.formula = formula
        self.item1 = item1
        self.item2 = item2
        self.description = description
        self.vocab = vocab
        self.color = color

    @staticmethod
    def combine(item1: Atom | Molecule, item2: Atom | Molecule, ui) -> Molecule | None:
        if item1.name in Molecules and item2.name in Molecules[item1.name].copy():
            molecule =  Molecules[item1.name][item2.name]
        elif item2.name in Molecules and item1.name in Molecules[item2.name].copy():
            molecule = Molecules[item2.name][item1.name]
        else:
            return None
        Molecule.create_info(item1, ui)
        Molecule.create_info(item2, ui)
        Molecule.create_info(molecule, ui)
        return molecule

    @staticmethod
    def create_info(molecule, ui):
        if not molecule.name in Molecule.created_molecules:
            Molecule.created_molecules.append(molecule.name)
            if ui != None:
                ui.create_new_info(molecule)

class Dihydrogen(Molecule):
    def __init__(self):
        super().__init__("Dihydrogen", "H2", item1=Hydrogen(), item2=Hydrogen(), animation=assets["Items"]["Molecules"]["Dihydrogen"], belt_img=assets["Items"]["Molecules"]["BeltDihydrogen"],
                         description="Dihydrogen is a colorless, odorless, and highly flammable diatomic gas made of two bonded hydrogen atoms. It is the lightest gas in existence—which made it great for lifting early airships, right up until the infamous Hindenburg disaster earned it a permanent 'Not to be used in Blimps!' warning label.")

    def copy(self):
        return Dihydrogen()
    
class Dioxygen(Molecule):
    def __init__(self):
        super().__init__("Dioxygen", "O2", item1=Oxygen(), item2=Oxygen(), animation=assets["Items"]["Molecules"]["Dioxygen"], belt_img=assets["Items"]["Molecules"]["BeltDioxygen"],
                         description="Dioxygen is a colorless, odorless diatomic gas made of two bonded oxygen atoms that makes up about 21% of Earth's atmosphere. Almost all of the Oxygen we breathe today was originally produced by ancient photosynthesizing microbes billions of years ago during an event that accidentally poisoned most other life on Earth at the time.", color=((100, 180, 220)))

    def copy(self):
        return Dioxygen()
    
class Hydroxyl(Molecule):
    def __init__(self):
        super().__init__("Hydroxyl", "OH", item1=Hydrogen(), item2=Oxygen(), animation=assets["Items"]["Molecules"]["Hydroxyl"], belt_img=assets["Items"]["Molecules"]["BeltHydroxyl"],
                         description="Hydroxyl is a RADICAL molecule containing one oxygen and one hydrogen atom, making it so chemically unstable and reactive that it lasts less than a second in the lower atmosphere. Despite its short lifespan, it is famously nicknamed the 'detergent of the atmosphere' because it rapidly breaks down pollutants and greenhouse gases like methane.", vocab=["radical"], color=((100, 50, 100)))

    def copy(self):
        return Hydroxyl()

class Hydridoiron(Molecule):
    def __init__(self):
        super().__init__("Hydridoiron", "FeH", item1=Hydrogen(), item2=Iron(), animation=assets["Items"]["Molecules"]["Hydridoiron"], belt_img=assets["Items"]["Molecules"]["BeltHydridoiron"],
                         description="Hydridoiron (also called iron hydride, though hydridoiron is much more fun to say) is an unstable molecule that tends to AUTOPOLYMERIZE on Earth, meaning it only naturally exists in extreme environments like the atmospheres of stars. Astronomers actually use its unique light signature to measure the magnetic fields of cool red dwarfs and sunspots.", vocab=["autopolymerize", "polymer"], color=((0, 80, 80)))

    def copy(self):
        return Hydridoiron()
    
class Wustite(Molecule):
    def __init__(self):
        super().__init__("Wustite", "FeO", item1=Oxygen(), item2=Iron(), animation=assets["Items"]["Molecules"]["Wustite"], belt_img=assets["Items"]["Molecules"]["BeltWustite"],
                         description="Wustite is an iron oxide mineral with a cubic crystal structure that forms in oxygen-poor environments and is naturally missing a few iron atoms in its lattice. Because it requires extreme heat and low oxygen to form, it is rare on Earth's surface and usually turns up in meteorites or trapped inside deep-Earth diamonds.", color=((110, 90, 40)))

    def copy(self):
        return Wustite()
    
class Water(Molecule):
    def __init__(self):
        super().__init__("Water", "H2O", item1=Dihydrogen(), item2=Oxygen(), animation=assets["Items"]["Molecules"]["Water"], belt_img=assets["Items"]["Molecules"]["BeltWater"],
                         description="Water is a tasteless, odorless liquid essential for all known forms of life that covers about 71% of Earth's surface—and unlike almost every other molecule on this list, it is completely EDIBLE. It is also one of the few substances on Earth that expands when it freezes, which is why ice cubes float instead of sinking to the bottom of the ocean.", vocab=["edible"], color=((40, 40, 80)))

    def copy(self):
        return Water()
    
class HydrogenPeroxide(Molecule):
    def __init__(self):
        super().__init__("Hydrogen Peroxide", "H2O2", item1=Oxygen(), item2=Water(), animation=assets["Items"]["Molecules"]["HydrogenPeroxide"], belt_img=assets["Items"]["Molecules"]["BeltHydrogenPeroxide"],
                         description="Hydrogen peroxide is a pale blue, slightly viscous liquid composed of two hydrogen atoms and two oxygen atoms that acts as a powerful oxidizing agent, commonly used in diluted form as a household disinfectant and bleaching agent. Interestingly, it is always sold in dark brown bottles because exposure to light accelerates its chemical breakdown into plain water and oxygen gas.", color=((50, 50, 170)))

    def copy(self):
        return HydrogenPeroxide()
    
class FerrylIon(Molecule):
    def __init__(self):
        super().__init__("Ferryl Ion", "FeO2+", item1=Dioxygen(), item2=Iron(), animation=assets["Items"]["Molecules"]["FerrylIon"], belt_img=assets["Items"]["Molecules"]["BeltFerrylIon"],
                         description=" The Ferryl Ion is a powerful, highly reactive oxoiron(IV) species that acts as a key player in many biological enzymatic reactions. Your liver relies on enzymes containing ferryl ions to break down toxins, medications, and other foreign chemicals so your body can safely flush them out.", color=((90, 40, 100)))

    def copy(self):
        return FerrylIon()

class Hematite(Molecule):
    def __init__(self):
        super().__init__("Hematite", "Fe2O3", item1=Wustite(), item2=FerrylIon(), animation=assets["Items"]["Molecules"]["Hematite"], belt_img=assets["Items"]["Molecules"]["BeltHematite"],
                         description="Hematite is a mineral form of iron(III) oxide that serves as one of the world's main iron ores and the primary ingredient in everyday rust. Even though it usually looks like a shiny metallic gray rock, scratching it leaves behind a bright blood-red powder—which is how it got its name from the Greek word for blood.")

    def copy(self):
        return Hematite()
    
class Magnetite(Molecule):
    def __init__(self):
        super().__init__("Magnetite", "Fe3O4", item1=Wustite(), item2=Hematite(), animation=assets["Items"]["Molecules"]["Magnetite"], belt_img=assets["Items"]["Molecules"]["BeltMagnetite"],
                         description="Magnetite is a naturally magnetic black mineral containing two different oxidation states of iron, and when permanently magnetized, it is known as lodestone. It is so sensitive to magnetic fields that it locks in the direction of Earth's magnetism when lava cools, giving scientists a permanent geological record of how Earth's magnetic poles have flipped over millions of years.")

    def copy(self):
        return Magnetite()
    
class IronOxyhydroxide(Molecule):
    def __init__(self):
        super().__init__("Iron Oxyhydroxide", "FeO(OH)", item1=Wustite(), item2=Hydroxyl(), animation=assets["Items"]["Molecules"]["IronOxyhydroxide"], belt_img=assets["Items"]["Molecules"]["BeltIronOxyhydroxide"],
                         description="Iron Oxyhydroxide naturally occurs as minerals like goethite and lepidocrocite, serving as a primary component of rust and rich, colorful soils. Early humans actually ground these earthy yellow and red minerals into pigments to create some of the world's oldest prehistoric cave paintings.")

    def copy(self):
        return IronOxyhydroxide()
    
class Monohydroxoiron(Molecule):
    def __init__(self):
        super().__init__("Monohydroxoiron", "FeOH", item1=Iron(), item2=Hydroxyl(), animation=assets["Items"]["Molecules"]["Monohydroxoiron"], belt_img=assets["Items"]["Molecules"]["BeltMonohydroxoiron"],
                         description="Monohydroxoiron is a reactive AQUEOUS species formed when iron partially HYDROLYZES in water. It acts as an important chemical stepping stone in natural waterways, helping bridge the gap between dissolved iron ions and solid rust minerals.", vocab=["aqueous", "hydrolyze"])

    def copy(self):
        return Monohydroxoiron()

class IronHydroxide(Molecule):
    def __init__(self):
        super().__init__("Iron Hydroxide", "Fe(OH)2", item1=Monohydroxoiron(), item2=Hydroxyl(), animation=assets["Items"]["Molecules"]["IronHydroxide"], belt_img=assets["Items"]["Molecules"]["BeltIronHydroxide"],
                         description="Iron Hydroxide is a compound that forms a pale green solid when iron reacts in oxygen-free, basic water solutions. Geologists call this compound 'green rust,' and some scientists believe it played a crucial role in helping spark the very first chemical reactions of life on ancient Earth.")

    def copy(self):
        return IronHydroxide()

#Molecules organization: smaller molecules are first key, larger (or same size) molecules are second key, value is the molecule created by combining them
Molecules = {"Hydrogen": {"Hydrogen": Dihydrogen(), "Oxygen": Hydroxyl(), "Iron": Hydridoiron(), "Hydroxyl":Water()},
            "Oxygen": {"Oxygen": Dioxygen(), "Iron": Wustite(), "Dihydrogen": Water(), "Water": HydrogenPeroxide()},
            "Iron": {"Dioxygen": FerrylIon(), "Hydroxyl": Monohydroxoiron()},
            "Dihydrogen": {"Dioxygen": HydrogenPeroxide()},
            "Wustite": {"Oxygen": FerrylIon(), "FerrylIon": Hematite(), "Hematite": Magnetite(), "Hydroxyl": IronOxyhydroxide()},
            "Hydroxyl": {"Monohydroxoiron": IronHydroxide(), "Hydroxyl": HydrogenPeroxide()}}

VocabDefinitions = {"radical": "a molecule with an unpaired electron, making it highly reactive",
         "autopolymerize": "a molecule that spontaneously reacts with itself to form a POLYMER",
         "polymer": "a large molecule composed of a repeated structure",
         "edible": "one of the only molecules that wont kill you when eatten",
         "aqueous": "a substance that is dissolved in water, signified with (aq) in chemical equations",
         "hydrolyze": "the breaking a chemical bonds in a compound by reacting it with water, typically splitting the molecule into two or more smaller parts."
}
    

    