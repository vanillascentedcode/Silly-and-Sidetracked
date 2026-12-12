# images needed: 
    # bg room
    # bg door
    # bg end 1
    # art portfolio
    # computer chat
define m = Character("xXThe_Dark_Monarch4434Xx")
define p = Character ("You")
label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    "Ah.. Today you wake up in another day of your mundane life."
    "But wait! Today is the day you start on your journey to create your own comic!"
    "It's been a dream of yours ever since you were a young creature.... And yesterday you finally had the guts to open the internet and post a forum ask for an artist."
    "How brave."
    "You open up your PC to check your page. SURELY loads of people have FLOCKED to join in on your absolutely wonderful pitch."
    scene bg computer
    "One notification."
    "what."

    menu: 
        "What do I do?"
        "Open the message":
            "Oh well. On the bright side there is some interest for your idea."
            
        "Cry in anguish":
            "You pathetically sob for a bit"
            "And then you open up the message anyways because you're still a bit desperate"
    scene bg computermessage
    "COMPUTER"
    #this will be like um wehere maya messages you and you meet her. maybe she can say like "xXThe_Dark_Monarch234356870Xx: *h3llo th3r3! luv ur comik id3a. i hav3 some sugg3stions. l3ts work together :3"
    #"coffeewithsulfur: thank you so much for showing interest! i assume your an artist?"
    #'xXThe_Dark_Monarch234356870Xx:ya i am amazing and the best i will help you
    # 'thanks! could you send me some of your art?"
    # xXThe_Dark_Monarch234356870Xx: yisyis l3mm3 send ovr
    #*sends broken png
    # 'im so sorry the file isn't working? do you have any other way to show me?"
    # xXThe_Dark_Monarch234356870Xx: hmmm...idk if i can send u another image. wait a few minutes...
    # xXThe_Dark_Monarch234356870Xx went offline
    scene bg room
    "Huh that was an interesting interaction."
    "Guess we'll have to wait a bit before-"
    "DING DONG"
    "  Huh? Someones at the door? But I didn't order anything recently..."   
menu:
    "Do I open the door?"
    "Open the door":
            scene bg door 
            pause .5
            scene bg dooropen
            show maya happy armdroopquiet with dissolve
            "    "
            jump opendoor1
    "Leave it":
        jump dontopen

label opendoor1:
    show maya happy armdrooptalking
    m "haihai it's me xXThe_Dark_Monarch234356870Xx :D"
    show maya happy armdroopquiet
    p "What."
    p "What are you doing at my house."
    show maya happy armdrooptalking
    m "didn't you want to see my art lolol"
    show maya happy armdroopquiet
    p "Not if it means coming into my house?????"
    show maya sad armdrooptalking
    m "wait.. does this mean you dont want me to do your art anymore..."
    menu:
        "No! You can still do the art...":
            show maya happy armdrooptalking
            m "yayyyy!!!!"
            scene bg door
            m "first lemme show u my supa awesome portfolio..."
            show image portfolio
            "Hm... It's.. Not that good.,,,,"
            "But better than anything you could do so I guess it's a start?"
            m "oki oki now that you've permantly agreed that I'm your artist with no chance of taking it back..."
            "wait what"
            m "we have to set out our first plan of business!"
            show maya happy armdroopquiet
            menu:
                "How should we start working?"
                "Start planning out the storyboard":
                    jump storyboard
                "Find a way to fund all comic-making costs":
                    jump funding
                "Try to get connections into the industry":
                    jump connections
                "Actually I don't think I want to work with you.":
                    jump psycho

            return
        "Yes??? You're a psycho dude.":
            jump psycho

label funding:
    p "Well you need money to make for like comic production and stuff..."
    p "And if we don't want to get involved with the industry, then we probably need to find a way to fund everything right??"
    m "yesyes makes sense makes sense makes sense."
    p "My only issue is I have no idea where we'd GET that funding from"
    m "hrmhrm.. well i've got a few ideas if you want them??"
    m "they may not be.... 100% legal tho.. mwehehehehehe..."
    menu:
        "...."
        "I mean if we have no other options...":
            p "Sure, what are your ideas?"
        "I do NOT trust a single one of your ideas."
            m "hey!!!! they're not that bad i swear..."
    m "we could either rob a bank (we risk jail but i can escape :D)"
    m "we could go to the casino and do some big winning"
    m "or we could sell our souls to an evil witch!"
    
label dontopen:
    "*DINGDINGDINGDING*"
    "Hm this person REALLY wants you to open the door."
    menu: 
        "Open it?"
        "Open the door":
            scene bg door 
            pause .5
            scene bg dooropen
            show maya happy armdroopquiet with dissolve
            "    "
            jump opendoor1
        "Nahhhhhh just ignore it":
            "BANGBANGBANGBANGBANGBANG"
            "It really would be a good idea to open the door..."
            menu:
                "Open the damn door.":
                    "You've finally come to your sense and opened the door!"
                    "You wonder who could be there..."
                    scene bg door 
                    pause .5
                    scene bg dooropen
                    show maya happy armdroopquiet with dissolve
                    "    "
                    jump opendoor1
                "Eh it's probably just a salesman":
                    scene door explode
                    "CRASH!!!"
                    p "MY DOOR?"
                    "???" "anyone home~~~"
                    p "WHO ARE YOU????"
                    jump opendoor1
label psycho:
    show maya mad quiet
    m "..."
    show maya mad talking
    m "you have no use for me now."
    show maya happy armdroopquiet

    show knife
    "WHAT."
    show maya happy armdroopquiet:
        xalign 0.6 yalign 0.4
        linear 0.5 xalign 0.4 yalign 0.6
        linear 0.5 xalign 0.6 yalign 0.4
        repeat
    show knife bloody:
        xalign 0.6 yalign 0.4
        linear 0.5 xalign 0.4 yalign 0.6
        linear 0.5 xalign 0.6 yalign 0.4
        repeat
    "AHHHHHHHHHHH"
    show maya happy armdrooptalking at truecenter
    show knife bloody at truecenter
    m "my work here is done :3"
    hide maya with dissolve 
    hide knife with dissolve
    p "OH MY GOD IM BLEEDING OUT I THINK IM GONNA DIE"
    p "WHY WOULD THAT GIRL DO THAT????"
    p "I NEED TO CALL AN AMBULANCE!!!!"
    p "...wait a second. I CANT AFFORD THE COSTS FOR HEALTHCARE!!!"
    menu:
        "WHAT DO I DO??"
        "bleed out and die":
            jump brokedeath
        "call an ambulance anyways":
            "they take one hour to pick up the phone."
            "and when they DO pick up they tell you it's gonna be another 5 hours to get there because there's currently 100 people in line for the ambulance because only 2 are working."
            jump brokedeath
label brokedeath:
    scene bg brokedeath
    p "Sigh... I guess it was always gonna be this way..."
    p "Dying alone..."
    p "Goodbye cruel world!"
    "ENDING 1 - Cause of death: horrible healthcare system"
    return