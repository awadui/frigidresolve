# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define m = Character("Me", color="#c8ffc8")
define y = Character("Yaman", color="#c8c8ff")
define b = Character("Baku", color="#ffc8c8")
define js = Character("Josh", color="#ffc8c8")
define jl = Character("Joel", color="#ffc8c8")
define w = Character("Winston", color="#ffc8c8")

# These variables define the skills the player has. 
# They can be used to determine what choices the player has, and how the story unfolds.
# These skills level up as the story progresses.

default skill_points = 0

default conversationalist = 0
default genius = 0
default deception = 0
default judgement = 0

default player_name = "Amin"
define mc = Character("[player_name]", color="#c8ffc8")

# The game starts here.

label start:

    "Before this story starts, what do you want to be called?"

    $ player_name = renpy.input("What is your name?", length = 20)
    $ player_name = player_name.strip()

    if player_name == "":
        $ player_name = "Amin"

    menu:
        
        "Is your name [player_name]?"

        "Yes.":
            jump day_1

        "No.":
            jump start

label day_1:

    play music "audio/Above the Surface! - 01 Start(4).ogg"

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # This shows a character sprite. 
    show sprite

    # These display lines of dialogue.

    menu:

        "Access Free Time (SkillTree)"

        "Yes.":
            $ skill_points += 2
            jump free_time
        
        "No.":
            scene black
            with dissolve

            return

label free_time:

    "You have [skill_points] skill points to spend. Which skill do you want to level up?"

    menu:
        "Conversationalist (Current: [conversationalist])" if skill_points > 0:
            $ conversationalist += 1
            $ skill_points -= 1
            jump free_time

        "Genius (Current: [genius])" if skill_points > 0:
            $ genius += 1
            $ skill_points -= 1
            jump free_time

        "Deception (Current: [deception])" if skill_points > 0:
            $ deception += 1
            $ skill_points -= 1
            jump free_time  

        "Judgement (Current: [judgement])" if skill_points > 0:
            $ judgement += 1
            $ skill_points -= 1
            jump free_time
    
        "Done.":
            jump day_1


return