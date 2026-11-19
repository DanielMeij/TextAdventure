import sys
# Its still a work in progress.
scene = "Office"
questions = False
relationship = 0
notes = "notes: "
correctAnswer = False

while scene == "Office":
        input("Colan Corvid: (June 3, 1929: Birds Eye Police HQ)")
        input("Colan Corvid: (I am currently sitting at my desk doing paperwork on a police report).")
        input("*Someone knocks on your door.")
        input("Colan Corvid: (Someone is knocking at my door. What should I do?)")
        print("1: Open the door.")
        print("2: 'Who is it?'")
        print("3: Ignore.")
        choice = int(input("Input a Number: "))
        if choice == 1:
                input("*You Open the door.")
                input("Colan Corvid: ...")
                input("Colan Corvid: 'Penelope?'")
                input("Penelope Peacock: 'Colan.'")
                input("Colan Corvid: (What Should I say next?)")
                print("1: 'I'm so happy to see you again!'")
                print("2: 'It has been a while hasen't it?'")
                print("3: 'Oh, It's you.'")
                choice = int(input("Input a Number: "))
                if choice == 1:
                        relationship += 1
                        input("Colan Corvid: 'I'm so happy to see you! I missed you?'")
                        input("Penelope Peacock: 'I missed you too. Sorry for not taking you calls, I was helping my brother for his business.'")
                        input("Colan Corvid: 'All is forgiven.'")
                        input("...")
                elif choice == 2:
                        input("Colan Corvid: 'It has been a while hasen't it?'")
                        input("Penelope Peacock: 'Sorry for not taking you calls, I was helping my brother for his business.'")
                        input("Colan Corvid: 'That is Understandable.'")
                        input("...")
                else:
                        relationship -= 1
                        input("Colan Corvid: 'Oh, its you.'")
                        input("Penelope Peacock: 'Yeah, Sorry for not taking you calls, I was helping my brother for his business.'")
                        input("Colan Corvid: 'That wasn't my problem, but alright.'")
                        input("...")
                input("Penelope Peacock: 'Anyways, My brother needs me for his help, So I have be moving away soon in a few days. It would be a long time before we meet again.'")
                input("Colan Corvid: 'That is very Unfortunate.'")
                input("Penelope Peacock: 'So, would this just be a good bye or do you have anything to say?'")
                input("Colan Corvid: (See would be leaving soon. We can't say goodbye yet, but just in case she leaves early, what should I do)?")
                print("1: Dance Together.")
                print("2: 'A Good FareWell.'")
                print("3: 'You Should Go.'")
                choice = int(input("Input a Number: "))
                if choice == 1:
                        relationship += 1
                        input("You walk over to the record player and play her favorite song.")
                        input("Penelope Peacock: 'Wait? Is This?!'")
                        input("Colan Corvid: 'your Favorite.'")
                        input("Colan Corvid: 'Shall We?'")
                        input("*both Colan and Penelope Hold hands and dance together.")
                        input("Penelope Peacock: 'Well that was fun. I hope we can do that again before I leave.'")
                        input("Colan Corvid: 'Until we meet again.'")
                        input("Penelope leaves out the door then closes it?")
                elif choice == 2:
                        input("Colan Corvid: Well, It has been an honor to see you again. Until we meet again!")
                        input("Penelope Peacock: Well, Ill see you then Colan.")
                        input("Penelope leaves out the door then closes it?")
                elif choice == 3:
                        relationship -= 1
                        input("Colan Corvid: 'I ask that you leave at this time.'")
                        input("Penelope Peacock: 'What happened to you? you i thought we were in love. What happened?'")
                        input("Penelope Peacock: 'Ill Just, See you then.'")
                        input("Penelope leaves out the door then closes it?")
        elif choice == 2:
                input("Colan Corvid: Who is it?")
                input("Penelope Peacock: Its me, Penelope. Can I come in?")
                input("Colan Corvid: (What Should I do)?")
                print("1. Open the Door.")
                print("2. 'I am currently busy.'")
                choice = int(input("Input a Number: "))
                if choice == 1:
                                input("*You Open the door.")
                                input("Colan Corvid: ...")
                                input("Colan Corvid: 'Penelope?'")
                                input("Penelope Peacock: 'Colan.'")
                                input("Colan Corvid: (What Should I say next?)")
                                print("1: 'I'm so happy to see you again!'")
                                print("2: 'It has been a while hasen't it?'")
                                print("3: 'Oh, It's you.'")
                                choice = int(input("Input a Number: "))
                                if choice == 1:
                                        relationship += 1
                                        input("Colan Corvid: 'I'm so happy to see you! I missed you?'")
                                        input("Penelope Peacock: 'I missed you too. Sorry for not taking you calls, I was helping my brother for his business.'")
                                        input("Colan Corvid: 'All is forgiven.'")
                                        input("...")
                                elif choice == 2:
                                        input("Colan Corvid: 'It has been a while hasen't it?'")
                                        input("Penelope Peacock: 'Sorry for not taking you calls, I was helping my brother for his business.'")
                                        input("Colan Corvid: 'That is Understandable.'")
                                        input("...")
                                elif choice == 3:
                                        relationship -= 1
                                        input("Colan Corvid: 'Oh, its you.'")
                                        input("Penelope Peacock: 'Yeah, Sorry for not taking you calls, I was helping my brother for his business.'")
                                        input("Colan Corvid: 'That wasn't my problem, but alright.'")
                                        input("...")
                                input("Penelope Peacock: 'Anyways, My brother needs me for his help, So I have be moving away soon in a few days. It would be a long time before we meet again.'")
                                input("Colan Corvid: 'That is very Unfortunate.'")
                                input("Penelope Peacock: 'So, would this just be a good bye or do you have anything to say?'")
                                input("Colan Corvid: (See would be leaving soon. We can't say goodbye yet, but just in case she leaves early, what should I do)?")
                                print("1: Dance Together.")
                                print("2: 'A Good FareWell.'")
                                print("3: 'You Should Go.'")
                                choice = int(input("Input a Number: "))
                                if choice == 1:
                                        relationship += 1
                                        input("You walk over to the record player and play her favorite song.")
                                        input("Penelope Peacock: 'Wait? Is This?!'")
                                        input("Colan Corvid: 'your Favorite.'")
                                        input("Colan Corvid: 'Shall We?'")
                                        input("*both Colan and Penelope Hold hands and dance together.")
                                        input("Penelope Peacock: 'Well that was fun. I hope we can do that again before I leave.'")
                                        input("Colan Corvid: 'Until we meet again.'")
                                        input("Penelope leaves out the door then closes it?")
                                elif choice == 2:
                                        input("Colan Corvid: Well, It has been an honor to see you again. Until we meet again!")
                                        input("Penelope Peacock: Well, Ill see you then Colan.")
                                        input("Penelope leaves out the door then closes it?")
                                elif choice == 3:
                                        relationship -= 1
                                        input("Colan Corvid: 'I ask that you leave at this time.'")
                                        input("Penelope Peacock: 'What happened to you? you i thought we were in love. What happened?'")
                                        input("Penelope Peacock: 'Ill Just, See you then.'")
                                        input("Penelope leaves out the door then closes it?")
                elif choice == 2:
                        relationship -= 1
                        input("Colan Corvid: 'I am currently busy right now. I ask you to leave.")
                        input("Penelope Peacock: Well I just want to let you know that I would be leaving in a few days. Guess we will talk agin at the train station.")
                        input("Penelope Walks away from your door.")
        elif choice == 3:
                relationship -= 1
                input("...")
                input("*The Door Knocks again.")
                input("Colan Corvid: (Someone is knocking at my door. What should I do?)")
                print("1: Open the door.")
                print("2: 'Who is it?'")
                print("3: Ignore.")
                choice = int(input("Input a Number: "))
                if choice == 1:
                                input("*You Open the door.")
                                input("Colan Corvid: ...")
                                input("Colan Corvid: 'Penelope?'")
                                input("Penelope Peacock: 'Colan.'")
                                input("Colan Corvid: (What Should I say next?)")
                                print("1: 'I'm so happy to see you again!'")
                                print("2: 'It has been a while hasen't it?'")
                                print("3: 'Oh, It's you.'")
                                choice = int(input("Input a Number: "))
                                if choice == 1:
                                        relationship += 1
                                        input("Colan Corvid: 'I'm so happy to see you! I missed you?'")
                                        input("Penelope Peacock: 'I missed you too. Sorry for not taking you calls, I was helping my brother for his business.'")
                                        input("Colan Corvid: 'All is forgiven.'")
                                        input("...")
                                elif choice == 2:
                                        input("Colan Corvid: 'It has been a while hasen't it?'")
                                        input("Penelope Peacock: 'Sorry for not taking you calls, I was helping my brother for his business.'")
                                        input("Colan Corvid: 'That is Understandable.'")
                                        input("...")
                                elif choice == 3:
                                        relationship -= 1
                                        input("Colan Corvid: 'Oh, its you.'")
                                        input("Penelope Peacock: 'Yeah, Sorry for not taking you calls, I was helping my brother for his business.'")
                                        input("Colan Corvid: 'That wasn't my problem, but alright.'")
                                        input("...")
                                input("Penelope Peacock: 'Anyways, My brother needs me for his help, So I have be moving away soon in a few days. It would be a long time before we meet again.'")
                                input("Colan Corvid: 'That is very Unfortunate.'")
                                input("Penelope Peacock: 'So, would this just be a good bye or do you have anything to say?'")
                                input("Colan Corvid: (See would be leaving soon. We can't say goodbye yet, but just in case she leaves early, what should I do)?")
                                print("1: Dance Together.")
                                print("2: 'A Good FareWell.'")
                                print("3: 'You Should Go.'")
                                choice = int(input("Input a Number: "))
                                if choice == 1:
                                        relationship += 1
                                        input("You walk over to the record player and play her favorite song.")
                                        input("Penelope Peacock: 'Wait? Is This?!'")
                                        input("Colan Corvid: 'your Favorite.'")
                                        input("Colan Corvid: 'Shall We?'")
                                        input("*both Colan and Penelope Hold hands and dance together.")
                                        input("Penelope Peacock: 'Well that was fun. I hope we can do that again before I leave.'")
                                        input("Colan Corvid: 'Until we meet again.'")
                                        input("Penelope leaves out the door then closes it?")
                                elif choice == 2:
                                        input("Colan Corvid: Well, It has been an honor to see you again. Until we meet again!")
                                        input("Penelope Peacock: Well, Ill see you then Colan.")
                                        input("Penelope leaves out the door then closes it?")
                                elif choice == 3:
                                        relationship -= 1
                                        input("Colan Corvid: 'I ask that you leave at this time.'")
                                        input("Penelope Peacock: 'What happened to you? you i thought we were in love. What happened?'")
                                        input("Penelope Peacock: 'Ill Just, See you then.'")
                                        input("Penelope leaves out the door then closes it?")
                elif choice == 2:
                                input("Colan Corvid: Who is it?")
                                input("Penelope Peacock: Its me, Penelope. Can I come in?")
                                input("Colan Corvid: (What Should I do)?")
                                print("1. Open the Door.")
                                print("2. 'I am currently busy.'")
                                choice = int(input("Input a Number: "))
                                if choice == 1:
                                                input("*You Open the door.")
                                                input("Colan Corvid: ...")
                                                input("Colan Corvid: 'Penelope?'")
                                                input("Penelope Peacock: 'Colan.'")
                                                input("Colan Corvid: (What Should I say next?)")
                                                print("1: 'I'm so happy to see you again!'")
                                                print("2: 'It has been a while hasen't it?'")
                                                print("3: 'Oh, It's you.'")
                                                choice = int(input("Input a Number: "))
                                                if choice == 1:
                                                        relationship += 1
                                                        input("Colan Corvid: 'I'm so happy to see you! I missed you?'")
                                                        input("Penelope Peacock: 'I missed you too. Sorry for not taking you calls, I was helping my brother for his business.'")
                                                        input("Colan Corvid: 'All is forgiven.'")
                                                        input("...")
                                                elif choice == 2:
                                                        input("Colan Corvid: 'It has been a while hasen't it?'")
                                                        input("Penelope Peacock: 'Sorry for not taking you calls, I was helping my brother for his business.'")
                                                        input("Colan Corvid: 'That is Understandable.'")
                                                        input("...")
                                                elif choice == 3:
                                                        relationship -= 1
                                                        input("Colan Corvid: 'Oh, its you.'")
                                                        input("Penelope Peacock: 'Yeah, Sorry for not taking you calls, I was helping my brother for his business.'")
                                                        input("Colan Corvid: 'That wasn't my problem, but alright.'")
                                                        input("...")
                                                input("Penelope Peacock: 'Anyways, My brother needs me for his help, So I have be moving away soon in a few days. It would be a long time before we meet again.'")
                                                input("Colan Corvid: 'That is very Unfortunate.'")
                                                input("Penelope Peacock: 'So, would this just be a good bye or do you have anything to say?'")
                                                input("Colan Corvid: (See would be leaving soon. We can't say goodbye yet, but just in case she leaves early, what should I do)?")
                                                print("1: Dance Together.")
                                                print("2: 'A Good FareWell.'")
                                                print("3: 'You Should Go.'")
                                                choice = int(input("Input a Number: "))
                                                if choice == 1:
                                                        relationship += 1
                                                        input("You walk over to the record player and play her favorite song.")
                                                        input("Penelope Peacock: 'Wait? Is This?!'")
                                                        input("Colan Corvid: 'your Favorite.'")
                                                        input("Colan Corvid: 'Shall We?'")
                                                        input("*both Colan and Penelope Hold hands and dance together.")
                                                        input("Penelope Peacock: 'Well that was fun. I hope we can do that again before I leave.'")
                                                        input("Colan Corvid: 'Until we meet again.'")
                                                        input("Penelope leaves out the door then closes it?")
                                                elif choice == 2:
                                                        input("Colan Corvid: Well, It has been an honor to see you again. Until we meet again!")
                                                        input("Penelope Peacock: Well, Ill see you then Colan.")
                                                        input("Penelope leaves out the door then closes it?")
                                                elif choice == 3:
                                                        relationship -= 1
                                                        input("Colan Corvid: 'I ask that you leave at this time.'")
                                                        input("Penelope Peacock: 'What happened to you? you i thought we were in love. What happened?'")
                                                        input("Penelope Peacock: 'Ill Just, See you then.'")
                                                        input("Penelope leaves out the door then closes it?")
                                elif choice == 2:
                                        relationship -= 1
                                        input("Colan Corvid: 'I am currently busy right now. I ask you to leave.")
                                        input("Penelope Peacock: Well I just want to let you know that I would be leaving in a few days. Guess we will talk agin at the train station.")
                                        input("Penelope Walks away from your door.")
                elif choice == 3:
                        relationship -= 1
                        input("...")
                        input("Colan Hears a *Hmph from behind the door, then hears the sound high heels fading.")
        input("...")
        input("*Another Knock comes from your door.")
        input("*A young Intern requested to open.")
        input("Intern: Sir Sir, We got a call. from officers outside.")
        input("Intern: It reports that we got a murder at Macaw Manor and we need you detective to solve it.")
        print("1. Looks like the world needs me. lets see who really done it")
        print("2. Nah, I won't be solving it for today.")
        choice = int(input("Input a Number: "))
        if choice == 1:
                input("Colan Corvid: Looks like the world needs me. lets see who really done it.")
        if choice == 2:
                input("Colan Corvid: Why is this place so busy. You know what I am not going.")
                input("And Just like that, Colan Corvid Got fired for not doing his job.")
                print("----------------------------------")
                print("Ending 1/5: FIRED")
                print("----------------------------------")
                sys.exit(0)
        scene = "Mansion Entrance."

while scene == "Mansion Entrance.":
        print("")
        input("Colan Corvid: (June 4, 1929: The Macaw's Mansion)")
        input("Colan Corvid: (Seems like the police are here first, there is Mason over there.)")
        input("Colan Corvid: Who should I speak to first?")
        print("1. Police")
        print("2. Mason")
        choice = int(input("Input a Number: "))
        if choice == 1:
                input("Colan Approached the police to see if they now know anything.")
                input("Police Officer: 'Ah Detective Corvid. How are you doing?'")
                input("Colan Corvid: (What Should I say?)")
                print("1. 'Im doing good.'")
                print("2. 'I Feel fine i think.'")
                print("3. 'Not so good.'")
                choice = int(input("Input a Number: "))
                if choice == 1:
                        input("Colan Corvid: 'I have been feeling great. Thank you.'")
                        input("police Officer: 'That is great to hear.'")
                elif choice == 2:
                        input("Colan Corvid: 'I had a rough sleep, but I should feel good for the day.'")
                        input("police Officer: 'Glad to hear that.'")
                elif choice == 3:
                        input("Colan Corvid: 'I went through a terrible night yesterday.'")
                        input("police Officer: 'That is rough to hear.'")
                input("Colan Corvid: I would like to ask you some questions about this case.")
                input("Police Officer: Ask anything. I have some information.")
                input("Colan Corvid: (What Should I ask?)")
                questions = True
                while  questions == True:
                        print("1. 'Who was the victim who was murdered?.'")
                        print("2. 'Did you find any evidence to who done it?'")
                        print("3. 'Are there any suspects or witnesses that can lead closer?'")
                        print("4. 'Thats all of the questions I had.'")
                        choice = int(input("Input a Number: "))
                        if choice == 1:
                                input("Colan Corvid: 'Who was the victim who was murdered?.'")
                                input("Police Officer: The Victim's name is Bejamin BlueJay. He was an executive for Macaw Industries.")
                                input("Police Officer: he was found in the bathroom, with 3 stabs to the chest.")
                        elif choice == 2:
                                input("Colan Corvid: 'Are there any suspects or witnesses that can lead closer?'")
                                input("Police Officer: 'We searched for more evidence, but we haven't found anything leading to an answer.'")
                        elif choice == 3:
                                input("Colan Corvid: 'Are there any suspects or witnesses that can lead closer?'")
                                input("Police Officer: 'We do have three suspects: '")
                                input("Police Officer: '1. Mary Macaw. The Wife of Mason.'")
                                input("Police Officer: '2. Harry Humming. The Chef of the Macaw Manor.'")
                                input("Police Officer: '3. Ryan Robin. The Butler of the Macaw Manor.'")
                                input("Police Officer: '4. Mason Macaw. The Owner of Macaw Manor and CEO of Macaw Industries.'")
                        elif choice == 4:
                                input("Colan Corvid: Thats all of the questions I had. Thank you.")
                                input("Police Officer: No problem.")
                                input("Colan Corvid: 'Now TO ask Mason what he saw?")
                                questions = False
                input("Colan Approached Mason Macaw to see if he knows anything.")
                input("Mason Macaw: 'Detective! How are you doing?'")
                input("Colan Corvid: (What Should I say?)")
                print("1. 'Im doing good.'")
                print("2. 'I Feel fine i think.'")
                print("3. 'Not so good.'")
                choice = int(input("Input a Number: "))
                if choice == 1:
                        input("Colan Corvid: 'I have been feeling great. Thank you.'")
                        input("Mason Macaw: 'Thats perfect, even for a detective.'")
                elif choice == 2:
                        input("Colan Corvid: 'I had a rough sleep, but I should feel good for the day.'")
                        input("Mason Macaw: 'Well at least your here to help me that is.'")
                elif choice == 3:
                        input("Colan Corvid: 'I went through a terrible night yesterday.'")
                        input("police Officer: 'Well, Sometimes the most important job is the hardest, Haha!'")
                input("Colan Corvid: I would like to ask you some questions about this case.")
                input("Police Officer: Ask anything. I have some information.")
                input("Colan Corvid: (What Should I ask?)")
                questions = True
                while  questions == True:
                        print("1. 'Who was the victim who was murdered?.'")
                        print("2. 'Do you know Who was the murderer?'")
                        print("3. 'What happened during the murder?'")
                        print("4. 'Thats all of the questions I had.'")
                        choice = int(input("Input a Number: "))
                        if choice == 1:
                                input("Colan Corvid: 'Who was the victim who was murdered?.'")
                                input("mason Macaw: It was an old friend of mine, His name was Benjamin Bluejay.")
                                input("Police Officer: He helped me with management my company, It was a shame he was killed.")
                        elif choice == 2:
                                input("Colan Corvid: 'Do you have and clues on Who was the murderer?'")
                                input("Mason Macaw: 'I, still have no clue who did it. And I don't have anything that would help yet.'")
                        elif choice == 3:
                                input("Colan Corvid: 'What happened during the murder?'")
                                input("Mason Macaw: 'Yes, me, Benjamin and the other executives were having a meeting at my office.'")
                                input("Mason Macaw: ' at 12:00 PM, Benjamin said that he needs to use the bathroom. I guide him directions while remaining at my office.'")
                                input("mason Macaw: 'Later at 1:00 PM I went to check on him. I searched the bathroom, he was not there.'")
                                input("Mason Macaw: 'me and the others searched around the house to find him.'")
                                input("Mason Macaw: At 2:00 PM, My wife scream and Benjamin was found in my bedroom dead.'")
                                input("Mason Macaw: We called the police imediately.'")
                        elif choice == 4:
                                input("Colan Corvid: Thats all of the questions I had. Thank you.")
                                input("Mason Macaw: Hopefully my information Helped.")
                                questions = False
        elif choice == 2:
                input("Colan Approached Mason Macaw to see if he knows anything.")
                input("Mason Macaw: 'Detective! How are you doing?'")
                input("Colan Corvid: (What Should I say?)")
                print("1. 'Im doing good.'")
                print("2. 'I Feel fine i think.'")
                print("3. 'Not so good.'")
                choice = int(input("Input a Number: "))
                if choice == 1:
                        input("Colan Corvid: 'I have been feeling great. Thank you.'")
                        input("Mason Macaw: 'Thats perfect, even for a detective.'")
                elif choice == 2:
                        input("Colan Corvid: 'I had a rough sleep, but I should feel good for the day.'")
                        input("Mason Macaw: 'Well at least your here to help me that is.'")
                elif choice == 3:
                        input("Colan Corvid: 'I went through a terrible night yesterday.'")
                        input("police Officer: 'Well, Sometimes the most important job is the hardest, Haha!'")
                input("Colan Corvid: I would like to ask you some questions about this case.")
                input("Police Officer: Ask anything. I have some information.")
                input("Colan Corvid: (What Should I ask?)")
                questions = True
                while  questions == True:
                        print("1. 'Who was the victim who was murdered?.'")
                        print("2. 'Do you know Who was the murderer?'")
                        print("3. 'What happened during the murder?'")
                        print("4. 'Thats all of the questions I had.'")
                        choice = int(input("Input a Number: "))
                        if choice == 1:
                                input("Colan Corvid: 'Who was the victim who was murdered?.'")
                                input("mason Macaw: It was an old friend of mine, His name was Benjamin Bluejay.")
                                input("Police Officer: He helped me with management my company, It was a shame he was killed.")
                        elif choice == 2:
                                input("Colan Corvid: 'Do you have and clues on Who was the murderer?'")
                                input("Mason Macaw: 'I, still have no clue who did it. And I don't have anything that would help yet.'")
                        elif choice == 3:
                                input("Colan Corvid: 'What happened during the murder?'")
                                input("Mason Macaw: 'Yes, me, Benjamin and the other executives were having a meeting at my office.'")
                                input("Mason Macaw: ' at 12:00 PM, Benjamin said that he needs to use the bathroom. I guide him directions while remaining at my office.'")
                                input("mason Macaw: 'Later at 1:00 PM I went to check on him. I searched the bathroom, he was not there.'")
                                input("Mason Macaw: 'me and the others searched around the house to find him.'")
                                input("Mason Macaw: At 2:00 PM, My wife scream and Benjamin was found in my bedroom dead.'")
                                input("Mason Macaw: We called the police imediately.'")
                        elif choice == 4:
                                input("Colan Corvid: Thats all of the questions I had. Thank you.")
                                input("Mason Macaw: Hopefully my information Helped.")
                                questions = False
                input("Colan Approached the police to see if they now know anything.")
                input("Police Officer: 'Ah Detective Corvid. How are you doing?'")
                input("Colan Corvid: (What Should I say?)")
                print("1. 'Im doing good.'")
                print("2. 'I Feel fine i think.'")
                print("3. 'Not so good.'")
                choice = int(input("Input a Number: "))
                if choice == 1:
                        input("Colan Corvid: 'I have been feeling great. Thank you.'")
                        input("police Officer: 'That is great to hear.'")
                elif choice == 2:
                        input("Colan Corvid: 'I had a rough sleep, but I should feel good for the day.'")
                        input("police Officer: 'Glad to hear that.'")
                elif choice == 3:
                        input("Colan Corvid: 'I went through a terrible night yesterday.'")
                        input("police Officer: 'That is rough to hear.'")
                input("Colan Corvid: I would like to ask you some questions about this case.")
                input("Police Officer: Ask anything. I have some information.")
                input("Colan Corvid: (What Should I ask?)")
                questions = True
                while  questions == True:
                        print("1. 'Who was the victim who was murdered?.'")
                        print("2. 'Did you find any evidence to who done it?'")
                        print("3. 'Are there any suspects or witnesses that can lead closer?'")
                        print("4. 'Thats all of the questions I had.'")
                        choice = int(input("Input a Number: "))
                        if choice == 1:
                                input("Colan Corvid: 'Who was the victim who was murdered?.'")
                                input("Police Officer: The Victim's name is Bejamin BlueJay. He was an executive for Macaw Industries.")
                                input("Police Officer: he was found in the bathroom, with 3 stabs to the chest.")
                        elif choice == 2:
                                input("Colan Corvid: 'Are there any suspects or witnesses that can lead closer?'")
                                input("Police Officer: 'We searched for more evidence, but we haven't found anything leading to an answer.'")
                        elif choice == 3:
                                input("Colan Corvid: 'Are there any suspects or witnesses that can lead closer?'")
                                input("Police Officer: 'We do have three suspects: '")
                                input("Police Officer: '1. Mary Macaw. The Wife of Mason.'")
                                input("Police Officer: '2. Harry Humming. The Chef of the Macaw Manor.'")
                                input("Police Officer: '3. Ryan Robin. The Butler of the Macaw Manor.'")
                                input("Police Officer: '4. Mason Macaw. The Owner of Macaw Manor and CEO of Macaw Industries.'")
                        elif choice == 4:
                                input("Colan Corvid: Thats all of the questions I had. Thank you.")
                                input("Police Officer: No problem.")
                                questions = False
                                
                input("Colan Corvid: (Thats everyone. Time to solve this mystery.)")
        scene = "Main"

while scene == "Main":
        input("Colan Corvid: (What Should I Do?)")
        print("1. Interrogate the suspects.")
        print("2. Search for Clues.")
        print("3. Look at notes.")
        print("4. Conclude Your Answer.")
        choice = int(input("Input a Number: "))
        if choice == 1:
                input("Colan Corvid: (Lets see what the suspects have to say?)")
                scene = "Suspects"
        elif choice == 2:
                input("Colan Corvid: (Lets Look for clues.)")
                input("Colan Corvid: (Where should I Search?)")
                print("1. Bathroom")
                print("2. bedroom")
                print("3. Meeting Room")
                choice = int(input("Input a Number: "))
                if choice == 1:
                        input("Colan Corvid: (Lets Check the Bathroom)")
                        scene = "Bathroom"
                elif choice == 2:
                        input("Colan Corvid: (Lets Check the Bedroom)")
                        scene = "Bedroom"
                elif choice == 3:
                        input("Colan Corvid: (Lets Check the Meeting Room)")
                        scene = "MeetingRoom"
        elif choice == 3:
                input()
        elif choice == 4:
                input("Colan Corvid: (Looks Like I got my Answer.)")
                scene = "Conclusion"

while scene == "Conclusion":
        input("Colan gathers the police officers and the suspects.")
        input("Police Officer: 'So, Who do we arrest?'")
        input("Police Officer: 'Was it Mary?'")
        input("Police Officer: 'Was it Harry?'")
        input("Police Officer: 'Was it Ryan?'")
        input("Police Officer: 'Or was it Mason?'")
        input("Colan Corvid: (Who was the murderer?)")
        print("1. Mary")
        print("2. Harry")
        print("3. Ryan")
        print("4. Mason")
        choice = int(input("Input a Number: "))
        if choice == 1:
                input("'Colan Corvid: The Suspect who Murdered Benjamin BlueJay...'")
                input("'Colan Corvid: was Mary!'")
                input("Mary Macaw: 'Pardon?'")
        elif choice == 2:
                input("'Colan Corvid: The Suspect who Murdered Benjamin BlueJay...'")
                input("'Colan Corvid: was Harry!'")
                input("Harry Humming: 'No Wait It wasen't Me!'")
        if choice == 3:
                input("'Colan Corvid: The Suspect who Murdered Benjamin BlueJay...'")
                input("'Colan Corvid: was Ryan!'")
                input("Ryan Robin: 'WHAT!'")
        elif choice == 4:
                correctAnswer = True
                input("'Colan Corvid: The Suspect who Murdered Benjamin BlueJay...'")
                input("'Colan Corvid: was Mason!'")
                input("Mason Macaw: 'What! How did you-'")
                input("Colan Corvid: 'Firstly, Your Feather was found near Benjamin. It was Red.'")
                input("Colan Corvid: 'Second, We found your journal. It turns out you hated Benjamin for using your money for his own gain.'")
                input("Colan Corvid: 'Thirdly, You said that you checked you came back to the meeting room. But the chef and butler found you going to your bedroom at 1:00 PM.'")
                input("Colan Corvid: Anything you would like to say?")
                input("Colan Corvid: (As fast as a desert eagle, Mason Attempted to run fast to escape.)")
                input("Colan Corvid: (Unfortunately for him, the police caught him in the end. He was arrested for the murder of Benjamin BlueJay.)")
                input("Colan Corvid: (My job isn't over yet, I must meet with someone at the docks.)")
                scene = "Ending"

while scene == "Ending":
        input("Colan then meets Penelope at the docks")
        input("Penelope Peacock: Colan.")
        input("Colan Corvid: Penelope.")
        if relationship < 0:
                input("Colan Corvid: (What should I say next?)")
                print("1. 'Im sorry for the way I treated you'")
                print("2. 'Im here to say goodbye.'")
                choice = int(input("Input a Number: "))
                if choice == 1:
                        relationship += 1
                        print("Colan Corvid: 'I want to say sorry for the way I treated you.'")
                        print("Penelope Peacock: its alright Colan I forgive you.")
                elif choice == 2:
                        input("Colan Corvid: 'Im here to say goodbye Penelope.'")
                        input("Penelope: Glad to that you are here Colan.")
                input("The boat arrive to pick Penelope up.")
                input("Penelope Peacock: 'Well I guess this is a farewell.")
                input('Colan Corvid: Farewell Penelope.')
        else:
                input("Colan Corvid: (What should I say next?)")
                print("1. 'I was hoping we would see eachother again someday.'")
                print("2. 'Im here to say goodbye.'")
                choice = int(input("Input a Number: "))
                if choice == 1:
                        relationship += 1
                        print("Colan Corvid: 'I was hoping that we would see eachother again, one day.'")
                        print("Penelope Peacock: .")
                elif choice == 2:
                        input("Colan Corvid: 'Im here to say goodbye Penelope.'")
                        input("Penelope: Glad to that you are here Colan.")
                input("The boat arrive to pick Penelope up.")
                input("Penelope Peacock: 'Well I guess this is a farewell.")
                input("'Colan Corvid: Farewell Penelope.'")
                input("'Penelope Peacock: Farewell Colan.'")
        if relationship > 0:
                input("And so, Colan Watches Penelope on the boat as it leaves.")
                input("A Few days later Colan Recieved a Letter.")
                input("Dear Colan.")
                input("How are you today?")
                input("I want to thank you for your kinded heart to care for me.")
                input("You brought back the nostalgia of when we first met, and showed that you would still care for others.")
                input("You are more than just a detecive, You are a friend. I hope we see eachother again.")
                input("Thank You.")
                input("- Penelope Peacock.")
                print("----------------------------------")
                print("Ending 5/5: Love is Forever")
                print("----------------------------------")
                sys.exit(0)
        else:
                input("And so, Colan Watches Penelope on the boat as it leaves.")
                input("A Few days later Colan Recieved a Letter.")
                input("Dear Colan.")
                input("How are you today?")
                input("I feel dissapointed of how you treated me the last time we met.")
                input("Its like you didn't care for me for all these years and pushed me away like i was nothing.")
                input("I thought you were a friend but I guess not. I would not mind not seeing you again.")
                input("A former friend.")
                input("- Penelope Peacock.")
                print("----------------------------------")
                print("Ending 4/5: Heartless Detective")
                print("----------------------------------")
                sys.exit(0)