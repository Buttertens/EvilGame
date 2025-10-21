define r = Character("Retep", color="#158615")
define s = Character("Skibidi Toilet", color="#ecea43")
define pov = Character("[povname]") # Define a character using the input name
default retep = 0
label start:
    scene space bg:
        zoom 2
    
    "Hello young one..."
    python:
        povname = renpy.input("Before we begin. What is your name?", length=32)
        povname = povname.strip()
        if not povname:
            povname = "Peter"

    "How are you [povname]?"
    menu:
        "Where am I?":
            "Space dumbass"
        
        "Good!":
            "That's great [povname]"
        
        "Fine":
            "Hmmm"

        "Bad...":
            "I don't give a shit."
    "Now, [povname], I will send you down to a distant land"
    "There you will seek get insane sloppy toppy..."

    scene feild bg with fade
    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show retep sus:
        zoom 5

    # These display lines of dialogue.

    r "Hey who are you!"

    r "I don't like the looks of yuh!"
    "This guy seems really evil."
    menu:
        "No harm":
            pov "I don't mean no harm yahear..."
            r "I don't likes yuh!"
            $ retep -= 1

        "Harm":
            pov "Hehehehehe, only if you make me ;P"
            r "Good that means your like me."
            $ retep += 1
    
    r "Anyway you better get out of here, I'm conducting my evil plans."

    menu:
        "No":
            pov "No, we're not done, daddy isn't done speaking!"
            r "Cringe!"
            return
        "Ok":
            pov "Alright I'll head out."
            r "Good..."
            pov "But where am I?"
            r "I don't know I'm evil!"
    "Hmm, where to go?"
    jump travels
label travels:
    menu:
        "Screams of the damned?":
            "You set off in the direction of the screams of the damned"
            "You then turn around because I'm not letting you die this early on"
            jump travels
        "Flower filled road":
            scene flowers bg with fade
            pov "Wow, this place is so sigma rizz"
    

    

