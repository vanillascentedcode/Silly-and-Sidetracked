# images needed: 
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
    #"coffeewithsulfur: thank you so much for showing interest! 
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
    m "sob sob (╥m╥)"
    menu:
        "No! You can still do the art...":
            show maya happy armdrooptalking
            m "wonderhoii!!!! (=>w<=)"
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
label storyboard:
    p "Well I mean obviously if we're making comic, we have to start storyboarding!"
    p "Do you have your art materials with you?"
    show maya happy armdrooptalking
    m "yis ofc ofc!"
    m "do u have like a script or anything..."
    show maya happy armdroopquiet
    p "Um, just for chapter 1..."
    show maya happy armbacktalking
    m "purrfect! u can write the next chapter while i draw the first!"
    show maya happy armdroopquiet
    "You and xXThe_Dark_Monarch4434Xx create together for the next few hours."
    p "You know dark monarch, we've been working together for a while but I don't even know that much about you!"
    show maya happy armdrooptalking
    m "huh really? i kinda feel like we've learnt a lot about eachother through working together!"
    show maya happy armdroopquiet
    p "Well I mean, I feel like I know a bit about your personality and the things you like, but nothing about your life."
    p "I mean I don't even know your actual name!"
    show expressionblush
    m "..."
    show maya happy armdrooptalking
    m "erm u wanna know my name...?"
    show maya happy armdroopquiet
    p "Yeah to be honest it feels a bit weird calling you dark monarch..."
    show maya armbackquiet
    m "...."
    show maya armbacktalking
    m "it's... Gertrude..."
    show maya happy armbackquiet
    "...."
    "You feel like that's a pretty normal name..."
    show maya happy armdrooptalking
    m "I'm really embarrased by it!!!"
    m "xXThe_Dark_Monarch4434Xx is way cooler :D"
    show maya happy armdroopquiet
    menu: 
        "It's a normal name":
            p "I don't get why you're so embarrased by your name."
            p "It's pretty normal."
            hide expressionblush
            show maya happy armbacktalking
            m "yeah but i could be xXThe_Dark_Monarch4434Xx instead!!!"
            show maya happy armbackquiet
            p "Sure okay."
        "It's a pretty name":
            p "I think your name is really pretty!!! There's no reason to be embarrased by it."
            show maya mad talking
            m "on celestia- really?? ;m;"
            show maya happy armbackquiet
            p "Yeah! Don't be so shy about it."
            show maya happy armdrooptalking
            m "ty.. dats really sweet o//o"
            hide expressionblush
            m "im still gonna keep using xXThe_Dark_Monarch4434Xx tho."
            show maya happy armbackquiet
            p "Oh okay."

        "You should be embarrased.":
            hide expressionblush
            show maya happy armbacktalking
            m "that's actually really mean."
            show maya happy armbackquiet
            p "I know."
    p "Anyways now that we've got the first chapter done..."
    p "We need to get people to read it..."
    p "I'm thinking we could take it to a publishing company, but that might be a bit difficult?"
    show maya happy armdrooptalking
    m "we could also publish it online 4 the netizens to gaze upon <.<"
    show maya happy armdroopquiet
    p "Hmmm"
    menu: 
        "Take the comic to a publishing company.":
            jump publishingend
        "Publish it online.":
            jump netizens
#ending 11:
label publishingend:
    scene bg comicbuilding with dissolve
    p "Okay we need to find out who would accept our comic for publishing..."
    p "We should be very careful in finding someone since we could get kicked out for being too desperate."
    show maya happy armdrooptalking  at right with moveinright
    m "hey hey you random dude. .v."
    show maya happy armdroopquiet
    p "No way."
    show saikikuniharu at left with dissolve:
        zoom 2.5
        yalign 0.0
    "Saiki Kuniharu" "Yes?"
    show maya happy armdrooptalking
    m "can u read and publish our comic pretty please"
    show maya happy armdroopquiet
    "Saiki Kuniharu" "Well um I can read it for you..."
    show maya happy armdrooptalking
    m "here u go!"
    show maya happy armdroopquiet
    "Saiki Kuniharu" "..."
    "Saiki Kuniharu" "Oh my goodness... This..."
    p "Oh no."
    "Saiki Kuniharu" "This is wonderful!!! We need to publish it immediately!"
    p "Okay that works I guess."
    "You and xXThe_Dark_Monarch4434Xx get your comic published and approved for more chapters."
    "You become great freinds, and keep working on it until it's finished publishing."
    "It get's relatively popular and you're both able to get your next idea approved!"
    "ENDING 11 - Silly and somehow NOT sidetracked!"
    return
#ending 9:
label netizens:
    p  "Publishing online sounds like it could be a good idea."
    p "No risk right?"
    m "mmm the problem would be that theres a good chance no one would see it... ('>m>)"
    p "We could always just promote it really hard!"
    p "A lot of the comics I find online I find through social media, so we could push it through there."
    p "I don't know much about social media though..."
    m "oooo i have some ideas... you could let me help you out! (owo)/"
    menu:
        "Sure! That works out really well":
            jump mcytend
        "For some reason I don't trust you":
            jump controversyend
label controversyend:
    p "I think I would prefer to just do it myself..."
    m "aw man.."
    p "Hey you can draw chapter 2 while I publish the comic."
    m "oki dokee."
    "You search up 'ways to post comics online' and find out about this site called WEBTOON"
    "Apparently it's kind of a sell out site but you've gotta start somewhere!"
    "After intense fiddling you get it uploaded! It'll probably take a while for anyone to see it there."
    "You decide to also post on social media as well."
    "You post the pages on instagram, tiktok, and also tumblr i guess."
    p "I can't wait for people to see this..."
    p "Gertrude, I've posted the comics online now."
    m "ooooo check the comments!!"
    "The art is kind of charming but the writing on this seriously sucks. Genuine sci-fi slop."
    p "WHAT THE HECK???"
    m "yayy they like my art!"
    p "I will not stand for this rudeness."
    p "*I don't think you could wrte anything better* Take that!"
    "I'm actually a published authour. Also it's write* If you think you have good writing check for a damn typo first."
    p "He's probably lying right."
    m "I could doxx him for you."
    menu:
        "Do it.":
            "xXThe_Dark_Monarch4434Xx writes up a twitter post details everything about the users life, trying to get people to hate train on them."
            "Little did the two of you know, the internet would take the other person's side"
            "You're both cancelled off of the face of the internet, and no one is willing to work with you anymore"
            "ENDING 9 - CANCELLED!"
            return
        "Maybe we should give up on internet publishing...":
            m "should we just reach out to a publishing studio then? :<"
            p "Yeah probably."
            jump publishingend
#ending 10
label mcytend:
    P "Yeah you can figure that out.."
    m "u just get to finishing the chapter 3 script, ill be on your computer doing internet stuff (>wo)>"
    p "Actually I don't think I want you on my-"
    "xXThe_Dark_Monarch4434Xx starts doing stuff on your computer."
    p "You know what. Whatever..."
    "You work on your script for a bit, until xXThe_Dark_Monarch4434Xx starts speaking to themself."
    m "whaat is up alien nation!!1! 2day we'll be streaming skywars all day! pls donate big sub number ."
    p "what. what is she doing."
    p "Gertrude what the hell are you doing."
    m "no dont call me that!!! we'll get doxxed!!!"
    p "????"
    p "WHY are you doing minecraft streaming we're meant to be promoting the comic."
    m "welll minecraft is mega popular rn and i love minecraft so we take minecraft people put them into comic people then boom boom we have loads of comic people yesyes!"
    p "What are you on about?"
    m "mmm no ones watching our stream yet (╥m╥)"
    m "yk actually whats mega popular is multiplayer smp"
    m "take my ipad and play with me."
    m "that'll rake in the views B3"
    menu:
        "What no.":
                m "ehhhh don't care"
        "Sure whatever"
    "xXThe_Dark_Monarch4434Xx shoves an ipad into your hands"
    m "get playing!!!"
    p "You know if you had this with minecraft on it I don't know why you decided to steal my computer"
    p "Also I don't even have minecraft how did you-"
    m "okay everyone i'm on today with my bestie and today im gonna rek them in pvp!!!!"
    p "How do you know I'm not gonna beat you, huh?"
    m "mwehehehe, game on!!"
    "Somehow the two of you get famous for your horrible minecraft skills"
    "You both get so successful you abandon working on the comic"
    "And live the rest of your lives as minecraft streamers"
    "(before xXThe_Dark_Monarch4434Xx got cancelled for doxxing)"
    "ENDING 10 - Minecraft streamers"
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
#ending 8
label bankrobbery:
    p "I feel like we could pull off a bankrobbery. Maybe."
    m "i finally get to live my henry stikmin fantasies..."
    p "That's nice."
    scene bg bank
    p "So we're really just going into this no plan?"
    m "eyup!"
    m "so 1st we gotta threaten the counter."
    p "I don't feel comfortable-"
    #maya wonders off
    p "Okay."
    m "Give us the money or we shoot!!!!"
    "Kobeni Higashiyama" "Ahhhh!!!! Okay I'll give it to you!!!"
    m "mwehehehehe.."
    "Kobeni Higashiyama" "Here you go!! Everything we have!"
    m "tank u berry much!"
    m "let's get out of here"
    "You rush outside and notice the cops approaching your location!"
    "You and xXThe_Dark_Monarch4434Xx try to run away-"
    "BANG BANG"
    p "ARGHHH MY LEG!"
    m "nooo!!! i'll save you"
    "xXThe_Dark_Monarch4434Xx drops the bag of money to help you out, but it gives the cops time to catch you."
    "You're both locked away in prison for the rest of your lives"
    "The silver lining would be that you're locked up together, but xXThe_Dark_Monarch4434Xx isn't the best company..."
    "ENDING 9 - LOCKED UP"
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
        linear 0.2 xalign 0.4 yalign 0.5
        linear 0.2 xalign 0.6 yalign 0.5
        repeat 2
    show knife bloody:
        xalign 0.6 yalign 0.5
        linear 0.2 xalign 0.4 yalign 0.6
        linear 0.2 xalign 0.6 yalign 0.5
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
#ending 7:
label greed:
        p "I want it fast and quick."
        p "Give us the spell."
        w "Very interesting..."
        show witch evil orb
        w "If that's what you ask..."
        scene bg room with dissolve
        show maya happy armdroopquiet with dissolve
        "   "
        p "Hm... I don't feel different..."
        m "check ur bank acc"
        "You open your bank account, and see 5 million dollars!!?!"
        p "OH MY GOD I'M RICH!!!"
        m "oooo nice"
        p "I could do so much with this... I could buy a house... A yacht..."
        p "I could fly to another country!"
        m "ummmm wasn't there like a reason we went to get this money."
        p "Hm..."
        p "I think so but I don't remember..."
        p "Oh well probably not important."
        p "Let's do some spending!"
        "You and xXThe_Dark_Monarch4434Xx live a life full of riches and money"
        "But you can't help but feel like something is missing..."
        "You two can't even remember why you met in the first place."
        scene mansion
        show maya sad armdrooptalking
        m "I CAN'T HANDLE BEING AROUND YOU ANYMORE. WE HAVE NOTHING IN COMMON."
        show maya sad armdroopquiet
        p "I CAN'T HANDLE BEING AROUND YOU EITHER!!! YOU'RE A FREAKING WEIRDO!!!!"
        show maya mad talking
        m "THAT'S IT. I'M NOT TALKING TO YOU ANYMORE."
        m "I'M LEAVING. I'M DONE."
        show maya mad quiet
        p "OKAY!! LEAVE!! SEE IF I CARE!!!"
        hide maya with dissolve
        p "..."
        "You spend the next few years of your life alone."
        "You realise you've never really had any friends."
        "And your not close at all with your family."
        "No ambitions."
        "No dreams."
        "No interests."
        "You realise the cost of the spell now."
        "ENDING 7 - A lonely existence"
label magicgirl: 
    p "I feel like the spell would come with too much a drawback, so I guess I'll take the magic item?"
    w "I see..."
    w ""
    show witch evil orb
    w "Have fun with your choice...."
    scene bg room with dissolve
    show maya happy armbackquiet with dissolve
#ending 6:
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
#ending 1:
label brokedeath:
    scene bg brokedeath
    p "Sigh... I guess it was always gonna be this way..."
    p "Dying alone..."
    p "Goodbye cruel world!"
    "ENDING 1 - Cause of death: horrible healthcare system"
    return