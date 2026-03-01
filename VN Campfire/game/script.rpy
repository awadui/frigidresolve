# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.


define h = Character("Hal", color="#c8c8ff")
define y = Character("Yaman", color="#c8c8ff")
define b = Character("Baku", color="#ffc8c8")
define js = Character("Josh", color="#ffc8c8")
define jl = Character("Joel", color="#ffc8c8")
define w = Character("Winston", color="#ffc8c8")
define u = Character("???", color="#c8c8c8")

# These variables define the skills the player has. 
# They can be used to determine what choices the player has, and how the story unfolds.
# These skills level up as the story progresses.

default skill_points = 0

default conversationalist = 0
default genius = 0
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

    play music "audio/Above the Surface! - 01 Start.ogg"

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg bedroom
    with dissolve

    # These display lines of dialogue.

    "" "You wake up feeling drowsy and glued to your bed. You remember school, and the thought of the exhausting test you took yesterday forces your eyelids open."

    "" "Reluctantly, you get up and go to get dressed. The curtains fly open and the light stings your eyes as you flinch back still half-asleep."
    
    "" "Waiting for you outside, you see your friend Hal waiting beside your grey sedan parked up beside the empty driveway." 
    
    mc "He seems distracted… guess I better go meet him."
    
    "" "You get dressed and make your way to his car. His gaze is fixated on somewhere in the distance, and he only reacts to you once you smack his shoulder."
    
    show hal base at left

    h "…ready to go?"

    scene bg car

    mc "Today’s gonna suck.. we gotta prepare for that meeting today. At least I’m not there by myself!"
    
    h "Wait, what meeting?"
    
    mc "You seriously forgot our first meeting for the Organization Team?!" 
    
    h "You never told me anything about that!"
    
    mc "I’m on the Design team, so that’s really not my responsibility. I’d assume the Team Planner would remember his role.."
    
    h "Well, we still got the full day ahead of us."
    
    mc "Hey, we made it. I’ll see you first period!"
    
    h "Yeah, I’ll see you…"

    scene bg lecturehall
    with dissolve

    "As the teacher rambles on about derivatives and quotients, you look to Hal sitting a couple desks away from you."
    
    show hal base at left

    h "Hey [player_name], remember that time in Grade 5 when we met?"
    mc "I remember I cried at the front doorstep because I didn’t wanna go. What a time, we’ve changed so much…"
    h "My favorite part was seeing that dead bird rotting outside the window."
    "You take a pause and contemplate Hal’s thoughts, and you wonder if he really meant that.."
    h "Joking! Dude, you look pale as hell, did you think I was being serious?"
    mc "Must’ve thought about it a bit much, my bad.."
    "The bell rings as soon as you finish talking, and you both head to meeting room together."


    "You reluctantly open the meeting room doors as Hal stands behind you."

    hide hal base

    scene bg leclec 
    with dissolve

    play music "audio/Above the Surface! - 02 Second Day.ogg"

    show 2 at right
    u "Hey guys, glad you could make it! I’m Yaman, the president of this team. And you are?"
    h "I’m Hal, and this is [player_name]. "
    y "Nice to meet you, [player_name] and Hal."
    "Yaman is interrupted by a clatter of brushes and a loud crashing noise that follows."
    u "Damn it, I suck at painting! What colors are we even using, anyway?"

    show 8 at left
    
    y "This is Joel, he’s… a member of the club. He’s very interesting..."
    jl "I can hear you, you know! And who are you two nobodies?"
    y "Ignore him, he’s like this to every new member. Let me show you around…!"
    "Yaman looks over and sees Hal sitting with Joel engaged in discussion."
    show hal base at center
    hide 2
    
    jl "I’m telling you, Blue is the best color for this!"
    h "Adding some deep blood red on the side would make it much more appealing."

menu:
    "Who do you side with?"

    "Side with Hal":
        jump hal_chosen
    
    "Side with Joel":
        jump joel_chosen
    
label hal_chosen:
    mc "Hey, I think Hal’s right about a deep blood red. It fits a lot better."
    h "See, it’s two against one. "
    "Gained Hal’s trust! +1 Conversationalist"
    $ conversationalist += 1
    $ skill_points += 1
    jump day_1_continued

label joel_chosen:
    mc "I think Joel’s right here, blue is a great addition."
    jl "See, someone who actually knows what they’re talking about!"
    "Gained Joel's respect. +1 Judgement!"
    $ judgement += 1
    $ skill_points += 1
    jump day_1_continued

label day_1_continued:
    "As you discuss, someone suddenly bursts through the door, startling everyone."
    hide hal base
    hide 8
    
    show baku happy at right
    u "Yo, am I late?? My bad guys, I thought I’d get here earlier."
    
    show 2 at left
    y "At least you’re in time for the role discussion.."
    b "Oh, new guys? ‘Sup, I’m Baku, I’m the co-pres of this team."
    y "Okay, as you guys know, *name* is on Design team and Hal is our Planner. Baku and Joel you already know, and…"
    "Yaman turns around and looks at a figure sitting in the background."
    mc "Who is that? I never noticed him when we came in, I kinda feel bad.."
    y "Winston! Get over here! We’re talking about roles now."
    hide baku happy
    show 5 at right
    w "What a waste, can this meeting be over already?"
    y "We have new members, and as the Technician it’s fairly important."
    w "Oh, hey guys…"
    "Club discussions continue and the meeting comes to a close."
    y "Alright guys, its over! Tomorrow we’ll discuss games and activities."

    menu:
        "Who do you talk to on the way home?"

        "Talk to Hal":
            jump talk_hal
        
        "Talk to Yaman":
            jump talk_yaman

show bg lecturehall
with fade

label talk_hal:  
    show hal base at left
    h "You ready for tomorrow?"
    mc "I guess so… it was so chaotic and all that talking made my head hurt."
    h "And who even was that dude at the end? Such a shut-in."
    mc "Haha, yeah…."
    "You nervously laugh as the both of you get near your house."
    mc "I’ll see you tomorrow."
    h "Yeah, see you. Better not forget!"
    mc "That’s rich coming from you.."
    jump day_2

label talk_yaman:
    show 2 at right
    y "Great work out there! You really handled those two nicely."
    mc "Thanks, it wasn’t much.."
    y "You’re seriously doing a ton for the team. Keep it up and I’ll replace Baku with you!"
    mc "Hey by they way, you don’t seem like you’re from here."
    y "Yeah, im originally from Turkey! I moved here for school. I’m learning a lot about the culture here"
    mc "Well, you sure seem assimilated already."
    "You head back to your house as you and him go opposite ways."
    jump day_2


label day_2:
"Another bleak morning, you wake up and head to school with Hal like normal. "
scene bg car
with dissolve

h "So, about Joel… He was an interesting guy, no?"
mc "I guess, he was more of an annoyance than anything."
"As you drive, you aren’t fully focused on the road. Maybe the exhaustion of yesterday.."
h "Apparently he’s gone missing, they say he never came home last night."
mc "That’s insane, what? I haven’t heard anything about that."
h "Wait, STOP!!"
"You notice the red traffic lights and slam on the brakes."
mc "Phew, close one…"
"You completely forget about the conversation you had in the car as you head to school."
mc "Hey, so about…"


mc "Hey, so what ideas have you come up with?"
h "Oh, you know. I heard that people wanted snow curling, so I recommended that."
mc "Wow, that’s great! I never thought people cared about that."
"As you continue talking, class ends and you head to today’s meeting"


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

        "Judgement (Current: [judgement])" if skill_points > 0:
            $ judgement += 1
            $ skill_points -= 1
            jump free_time
    
        "Done.":
            jump day_1


return