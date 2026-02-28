# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define m = Character("Me", color="#c8ffc8")

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show sprite

    # These display lines of dialogue.

    m "Why are you here? I thought I was alone."

    m "I guess I was wrong."

    m "I hope you don't mind me asking, but do you want to play a game?"

    "I don't have any games, but I can make one up if you want."

    m "Sure, why not? I have nothing better to do."

    "Great! Let's play a game of hide and seek. I'll count to ten, and you hide. Ready?"

    m "Ready."

    "One... Two... Three... Four... Five... Six... Seven... Eight... Nine... Ten! Ready or not, here I come!"
    # This ends the game.

    return
