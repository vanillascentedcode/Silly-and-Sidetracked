# images needed: 
    # bg room
    # bg door
    # bg end 1
    # art portfolio
    # computer chat
define m = Character("xXThe_Dark_Monarch4434Xx")
define p = Character ("You")
define w = Character("Witch")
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
    m "haihai it's me xXThe_Dark_Monarch234356870Xx ₍₍⚞(=ˆvˆ=)⚟⁾⁾"
    show maya happy armdroopquiet
    p "What."
    p "What are you doing at my house."
    show maya happy armdrooptalking
    m "i found ur address online by stalking ur internet data!"
    m "didn't you want to see my art lolol (=˃,˂=)"
    show maya happy armdroopquiet
    p "Not if it means coming into my house?????"
    show maya sad armdrooptalking
    m "wait.. does this mean you dont want me to do your art anymore..."
    m "sob sob (╥﹏╥)"
    menu:
        "No! You can still do the art...":
            show maya happy armdrooptalking
            m "yayyyy!!!! (˶>⩊<˶)"
            scene bg door
            show maya happy armdrooptalking
            m "first lemme show u my supa awesome portfolio..."
            #show image portfolio
            "Hm... It's.. Not that good.,,,,"
            "But better than anything you could do so I guess it's a start?"
            hide image portfolio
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
    show maya happy armdrooptalking
    m "yesyes makes sense makes sense makes sense."
    show maya happy armdroopquiet
    p "My only issue is I have no idea where we'd GET that funding from"
    show maya happy armbacktalking
    m "hrmhrm.. well i've got a few ideas if you want them??"
    show maya happy armdrooptalking
    m "they may not be.... completely legal tho.. mwehehehehehe..."
    show maya happy armdroopquiet
    menu:
        "...."
        "I mean if we have no other options...":
            p "Sure, what are your ideas?"
        "I do NOT trust a single one of your ideas.":
            show maya mad talking
            m "hey!!!! they're not that bad i swear..."
    show maya happy armbacktalking
    m "we could either rob a bank (we risk jail but i can escape :D)"
    m "we could go to the casino and do some big winning"
    m "or we could sell our souls to an evil witch!"
    show maya happy armbackquiet
    p "All those options sound like terrible ideas..."
    show maya happy armdrooptalking
    m "do u have anything else we could do (· 3 ·) ?"
    show maya happy armdroopquiet
    p "No..."
    show maya happy armdrooptalking
    m "wellllll what option dya think we should go 4?"
    menu: 
        "Hmm..."
        "Rob a bank":
            jump bankrobbery
        "Casino":
            "lets go gambling!"
            jump gambling
        "Evil witch":
            jump witch
    return
label witch:
    p "You know I sort of feel like selling our souls would be the least finanically risky option..."
    p "I'd rather have no soul than be in debt."
    m "i've never had a soul so it's good ur willing to sell urs first"
    p "???"
    m "anyywayys i've got some good hookups for a local witch!"
    m "a friend of a friend type scenario yk?"
    p "I have no clue how you friend of a friend that type of thing but okay"
    m "it dooooes take a few rituals to get to the witch tho"
    m "do u happen to have any salamander bones?"
    p "Why the hell would I have that."
    m "okay okay i'll provide :3"
    p "Why the hell do YOU have that."
    m "and i'm sure u probably have human blood in you as well right?"
    p "Yes???"
    show maya happy armbacktalking
    m "Okay perfect!"
    m "let me just"
    show maya happy armdroopquiet
    show knife
    p "..."
    show maya happy armdroopquiet:
        xalign 0.6 yalign 0.5
        linear 0.2 xalign 0.6 yalign 0.5
        linear 0.2 xalign 0.4 yalign 0.5
        repeat 2
    show knife bloody:
        xalign 0.6 yalign 0.5
        linear 0.2 xalign 0.6 yalign 0.6
        linear 0.2 xalign 0.4 yalign 0.5
        repeat 2
    "OUCH!"
    show maya happy armdroopquiet at truecenter
    show knife bloody at truecenter
    p "What the hell-"
    show maya happy armdrooptalking
    m "okay now all i need to do is just do this, this, and this!"
    scene black with dissolve
    show witch normal orb at left with dissolve
    w "Hello there mortal humans..."
    w "I see you've summoned me..."
    show maya happy armdrooptalking at right with dissolve
    m "yep yep! we're here to sell our souls!"
    m "we want lot's cash."
    show maya happy armdroopquiet
    w "Hm Hm..."
    w "Very interesting..."
    w "Well I'm sure you two must know my magic come at a price?"
    p "I mean we're offering you our souls..."
    w "Not that kind of price. Your soul is just... A service cost to put it that way."
    w "Magic always comes at a cost, drawback, or limitation."
    w "My orb is powerful but it can only create what it's given"
    m "oh so ur magic comes from that little sparkly thing."
    w "You will refer to the orb with RESPECT. And yes. It does."
    m "kewlll :D"
    w "So getting back to the topic on hand."
    w "I will give you a choice of your fate."
    w "I will either give you a magic item, and you'll need figure out how to use it to reach your goal"
    w "Or, if you want it nice and easy."
    w "I can perform a little reality bending spell for you, that will give you all you desire."
    w "And the magic will take the cost for you."
    p "Hmm...."
    menu: 
        "Ask for the magic item":
            jump magicgirl
        "Ask for the reality bending spell":
            jump greed
        "Steal the orb.":
            jump stealorb
    return

label stealorb:
    "*snatch*"
    #audio
    show witch normal orbless
    pause 1
    show witch no arms
    pause 2
    show witch evil orbless
    w "What. Did. You. Just. Do."
    p "Take that evil lady! We'll just use the magic ourselves!"
    m "ermm idk if thats a good idea-"
    p "I mean I'm sure it's not that hard-"
    "ZAP"
    #audio
    p "We can probably figure it out..."
    w "You don't know what you're dealing with. The magic you have in your hands."
    p "Um... Er..."
    "PEW PEW."
    #audio
    show witch evil handsback
    w "I'm happy to watch what becomes of you."
    # audio woosh woosh
    p "What. Whats happening!!!"
    # everything goes bright
    scene white with dissolve
    pause 0.2
    scene bg ponyville at truecenter with dissolve:
        zoom 0.5
    show maya happy armdroopquiet with dissolve
    "...."
    p "Where the fuck are we."
    show maya at left
    show twilightsparkle at right with moveinright: 
        zoom 0.5
    "Twilight Sparkle" "Hello there! Welcome to Ponyville!"
    show maya happy armdrooptalking
    #make her spin if u have the time
    m "OH MY GOD ITS TWILIGHT SPARKLE!!!!"
    "ENDING MANE 6 - Trapped in MLP"
    return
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