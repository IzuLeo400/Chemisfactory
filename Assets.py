from scripts.sprites import Animation, load_image, load_tile_sheet


assets = {
            "Tiles": {
                "Sources": {
                    "HydrogenSource": Animation(load_tile_sheet('Tiles/Sources/HydrogenSource.png')),
                    "OxygenSource": Animation(load_tile_sheet('Tiles/Sources/OxygenSource.png')),
                    "IronSource": Animation(load_tile_sheet('Tiles/Sources/IronSource.png')),
                },
                "Structures": {
                    "Miner": Animation(load_tile_sheet('Tiles/Structures/Miner.png')),
                    "Belt": Animation(load_tile_sheet('Tiles/Structures/Belt.png', area=(1, 4), tile_size=16), img_dur=7),
                    "BeltTurn": Animation(load_tile_sheet('Tiles/Structures/BeltLeft.png', area=(1, 4), tile_size=16), img_dur=7),
                    "Bonder": Animation(load_tile_sheet('Tiles/Structures/Bonder.png')),
                    "SuperBonder": Animation(load_tile_sheet('Tiles/Structures/SuperBonder.png')),
                    "BrokenBonder": Animation(load_tile_sheet('Tiles/Structures/BrokenBonder.png')),
                    "BeltSplitter": Animation(load_tile_sheet('Tiles/Structures/BeltSplitter.png', area=(1, 4), tile_size=16), img_dur=7),
                    "BeltMerger": Animation(load_tile_sheet('Tiles/Structures/BeltMerger.png', area=(1, 4), tile_size=16), img_dur=7),
                    "Storage": Animation(load_tile_sheet('Tiles/Structures/Storage.png')),
                    "Goal": Animation(load_tile_sheet('Tiles/Structures/Goal.png')),
                },
            },
            "Player": {
                "Idle": {
                    "s": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(0, 0), area=(2, 1), tile_size=32), img_dur=12),
                    "d": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(0, 1), area=(2, 1), tile_size=32), img_dur=12),
                    "w": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(0, 2), area=(2, 1), tile_size=32), img_dur=12),
                    "a": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(0, 1), area=(2, 1), tile_size=32, flipped=True), img_dur=12),
                },
                "Walk": {
                    "s": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(0, 3), area=(4, 1), tile_size=32), img_dur=5),
                    "d": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(0, 4), area=(4, 1), tile_size=32), img_dur=5),
                    "w": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(0, 5), area=(4, 1), tile_size=32), img_dur=5),
                    "a": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(0, 4), area=(4, 1), tile_size=32, flipped=True), img_dur=5),
                },
                "Mine": {
                    "s": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(4, 0), area=(4, 1), tile_size=32), img_dur=12),
                    "d": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(4, 1), area=(4, 1), tile_size=32), img_dur=12),
                    "w": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(4, 2), area=(4, 1), tile_size=32), img_dur=12),
                    "a": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(4, 1), area=(4, 1), tile_size=32, flipped=True), img_dur=12),
                },
                "Build": {
                    "s": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(4, 3), area=(4, 1), tile_size=32), img_dur=12),
                    "d": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(4, 3), area=(4, 1), tile_size=32), img_dur=12),
                    "w": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(4, 3), area=(4, 1), tile_size=32), img_dur=12),
                    "a": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(4, 3), area=(4, 1), tile_size=32, flipped=True), img_dur=12),
                },
                "Deconstruct": {
                    "s": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(4, 3), area=(4, 1), tile_size=32), img_dur=12),
                    "d": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(4, 3), area=(4, 1), tile_size=32), img_dur=12),
                    "w": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(4, 3), area=(4, 1), tile_size=32), img_dur=12),
                    "a": Animation(load_tile_sheet('Player/action_spritesheet.png', start_pose=(4, 3), area=(4, 1), tile_size=32, flipped=True), img_dur=12),
                },
            },
            "UI":{
                "Cursor": load_image('UI/Cursor.png'),
                "Arrow": load_image('UI/Arrow.png', rotation=-90),
                "V": load_image('UI/V.png'),
                "Inventory":
                {
                    None: load_image('UI/hotbar.png'),
                    "exit": load_image('UI/exit.png'),
                    "selected": load_image('UI/selected.png')
                },
                "Font": 
                {
                    "0": load_image('UI/font/symbols/0.png'),
                    "1": load_image('UI/font/symbols/1.png'),
                    "2": load_image('UI/font/symbols/2.png'),
                    "3": load_image('UI/font/symbols/3.png'),
                    "4": load_image('UI/font/symbols/4.png'),
                    "5": load_image('UI/font/symbols/5.png'),
                    "6": load_image('UI/font/symbols/6.png'),
                    "7": load_image('UI/font/symbols/7.png'),
                    "8": load_image('UI/font/symbols/8.png'),
                    "9": load_image('UI/font/symbols/9.png'),
                    "-": load_image('UI/font/symbols/-.png'),
                    ",": load_image('UI/font/symbols/,.png'),
                    "'": load_image("UI/font/symbols/'.png"),
                    ".": load_image("UI/font/symbols/..png"),
                    "%": load_image("UI/font/symbols/%.png"),
                    ";": load_image("UI/font/symbols/;.png"),
                    "(": load_image("UI/font/symbols/(.png"),
                    ")": load_image("UI/font/symbols/).png"),
                    "+": load_image("UI/font/symbols/+.png"),
                    "—": load_image("UI/font/symbols/—.png"),
                    "/": load_image("UI/font/symbols/slash.png"),
                    "?": load_image("UI/font/symbols/question.png"),
                    "!": load_image("UI/font/symbols/!.png"),
                    
                },
                "ProgressBar":{
                    "Mine": {
                        None: Animation(load_tile_sheet('UI/emptyMine.png')),
                        "full": Animation(load_tile_sheet('UI/fullMine.png')),
                    },
                    "Build": {
                        None: Animation(load_tile_sheet('UI/emptyBuild.png')),
                        "full": Animation(load_tile_sheet('UI/fullBuild.png')),
                    },
                    "Deconstruct": {
                        None: Animation(load_tile_sheet('UI/emptyDeconstruct.png')),
                        "full": Animation(load_tile_sheet('UI/fullDeconstruct.png')),
                    },
                }, 
            },
            "Background": load_image('Background/background.jpg'),
            "Items": {
                "Atoms": {
                    "Hydrogen": Animation(load_tile_sheet('Items/Hydrogen.png')),
                    "Oxygen": Animation(load_tile_sheet('Items/Oxygen.png')),
                    "Iron": Animation(load_tile_sheet('Items/Iron.png')),
                    "BeltHydrogen": load_image('Items/BeltHydrogen.png'),
                    "BeltOxygen": load_image('Items/BeltOxygen.png'),
                    "BeltIron": load_image('Items/BeltIron.png'),
                },
                "Molecules": {
                    "Dihydrogen": Animation(load_tile_sheet('Items/Dihydrogen.png')),
                    "BeltDihydrogen": load_image('Items/BeltDihydrogen.png'),
                    "Hydroxyl": Animation(load_tile_sheet('Items/Hydroxyl.png')),
                    "BeltHydroxyl": load_image('Items/BeltHydroxyl.png'),
                    "Water": Animation(load_tile_sheet('Items/Water.png')),
                    "BeltWater": load_image('Items/BeltWater.png'),
                    "Dioxygen": Animation(load_tile_sheet('Items/Dioxygen.png')),
                    "BeltDioxygen": load_image('Items/BeltDioxygen.png'),
                    "Hydridoiron": Animation(load_tile_sheet('Items/Hydridoiron.png')),
                    "BeltHydridoiron": load_image('Items/BeltHydridoiron.png'),
                    "Wustite": Animation(load_tile_sheet('Items/Wustite.png')),
                    "BeltWustite": load_image('Items/BeltWustite.png'),
                    "HydrogenPeroxide": Animation(load_tile_sheet('Items/HydrogenPeroxide.png')),
                    "BeltHydrogenPeroxide": load_image('Items/BeltHydrogenPeroxide.png'),
                    "FerrylIon": Animation(load_tile_sheet('Items/FerrylIon.png')),
                    "BeltFerrylIon": load_image('Items/BeltFerrylIon.png'),
                    "Hematite": None, #Animation(load_tile_sheet('Items/Hematite.png')),
                    "BeltHematite": None, #load_image('Items/BeltHematite.png'),
                    "Magnetite": None, #Animation(load_tile_sheet('Items/Magnetite.png')),
                    "BeltMagnetite": None, #load_image('Items/BeltMagnetite.png'),
                    "IronOxyhydroxide": None, #Animation(load_tile_sheet('Items/IronOxyhydroxide.png')),
                    "BeltIronOxyhydroxide": None, #load_image('Items/BeltIronOxyhydroxide.png'),
                    "Monohydroxoiron": None, #Animation(load_tile_sheet('Items/Monohydroxoiron.png')),
                    "BeltMonohydroxoiron": None, #load_image('Items/BeltMonohydroxoiron.png'),
                    "IronHydroxide": None, #Animation(load_tile_sheet('Items/IronHydroxide.png')),
                    "BeltIronHydroxide": None, #load_image('Items/BeltIronHydroxide.png'),
                },
                
            }
        }