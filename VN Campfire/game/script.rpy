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

    menu:

    m "I hope you don't mind me asking, but do you want to play a game?"

        "Play a game with Eileen.":

        jump play_game

        "Do not play a game with Eileen.":

        jump do_not_play

    label play_game:

        "Great! Let's play a game of hide and seek. I'll count to ten, and you hide. Ready?"

        m "Ready."

        "One... Two... Three... Four... Five... Six... Seven... Eight... Nine... Ten! Ready or not, here I come!"
    
        "You hide behind the couch, trying to stay quiet. You can hear Eileen's footsteps as she searches for you."

        "After a few moments, you hear her footsteps getting closer. You hold your breath, hoping she won't find you."
    
        "Suddenly, Eileen's footsteps stop right in front of you. You can feel her presence, but she doesn't seem to see you."
    
        "You wait for a moment, hoping she'll move on, but she just stands there. You can feel the tension building as you try to stay hidden."
    
        "Finally, after what feels like an eternity, Eileen starts moving again. You can hear her footsteps fading away as she continues her search."
    
        "You let out a sigh of relief, grateful that she didn't find you. You decide to stay hidden for a little while longer, enjoying the thrill of the game."
    
        "Eventually, you decide to come out of hiding and reveal yourself to Eileen. She looks surprised but happy to see you."
    
        "Thanks for playing with me! That was fun, Eileen says with a smile."
    
        "You smile back, feeling happy that you were able to have a fun time with Eileen. You both decide to play another game, eager to spend more time together."
        
        return
        

    label do_not_play:

        m "Oh, I see. That's okay. Maybe we can play another time."

        scene black
        with dissolve

        "You made the wrong choice..."

        return
    
