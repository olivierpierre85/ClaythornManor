# Map choices for the Drunk (Samuel Manning), Friday evening
#
# After the letter, before the billiard room. A footman turns him back below
# stairs, and he tries the bedroom doors without knocking (unfit_behaviour).
# Going to the billiard room ends
# the map: he drinks there until he falls asleep (2_billiard_room.rpy).
# His own room is the retire exit, so it is not listed here.

label drunk_day1_evening_map_menu:
    python:
        drunk_day1_evening_map_menu = TimedMenu(
            "drunk_day1_evening_map_menu",
            [
            # Servants' floor (a footman turns him back at the top of the stairs)
            map_choice('kitchen', 'drunk_day1_evening_downstairs_blocked'),
            map_choice('scullery', 'drunk_day1_evening_downstairs_blocked'),
            map_choice('garage', 'drunk_day1_evening_downstairs_blocked'),
            map_choice('gun_room', 'drunk_day1_evening_downstairs_blocked'),
            # Ground floor
            map_choice('tea_room', 'drunk_day1_evening_tea_room', 20),
            map_choice('dining_room', 'drunk_day1_evening_dining_room', 10),
            map_choice('manor_garden', 'drunk_day1_evening_garden', 10),
            map_choice('entrance_hall', 'drunk_day1_evening_entrance_hall', 10),
            map_choice('servant_stairs', 'drunk_day1_evening_servant_stairs', 10),
            map_choice('portrait_gallery', 'drunk_day1_evening_portrait_gallery', 10),
            map_choice('library', 'drunk_day1_evening_library', 20),
            # Bedrooms (he tries the handles without knocking: most are locked,
            # Miss Baxter's and Lady Claythorn's are not -> unfit_behaviour)
            map_choice('bedroom_lad', 'drunk_day1_evening_bedroom_lad', 5),
            map_choice('bedroom_host', 'drunk_day1_evening_bedroom_host'),
            map_choice('bedroom_broken', 'drunk_day1_evening_bedroom_broken', 5),
            map_choice('bedroom_nurse', 'drunk_day1_evening_bedroom_nurse', 5),
            map_choice('bedroom_doctor', 'drunk_day1_evening_bedroom_doctor', 5),
            map_choice('bedroom_psychic', 'drunk_day1_evening_bedroom_psychic'),
            map_choice('bedroom_captain', 'drunk_day1_evening_bedroom_captain', 5),
            # Attic
            map_choice('storage', 'drunk_day1_evening_attic_default'),
            map_choice('males_room', 'drunk_day1_evening_attic_default'),
            map_choice('females_room', 'drunk_day1_evening_attic_default'),
            map_choice('attic_butler_room', 'drunk_day1_evening_attic_default'),
            # Specific actions
            TimedMenuChoice('Go to the billiard room for a drink', 'drunk_day1_evening_billiard_room', 0, early_exit=True, room='billiard_room'),
            TimedMenuChoice('Retire for the night', 'generic_cancel', early_exit=True, room='bedroom_drunk'),
        ], is_map = True)

    return


# ------------------------------------
#   DOWNSTAIRS (blocked)
#   A footman is coming up as he goes down, and steers him to the
#   billiard room. Every room below stairs closes with it.
# ------------------------------------
label drunk_day1_evening_downstairs_blocked:

    $ all_menus[drunk_details.saved_variables["day1_evening_map_menu"].id].hide_specific_choice(default_room_text('kitchen'))
    $ all_menus[drunk_details.saved_variables["day1_evening_map_menu"].id].hide_specific_choice(default_room_text('scullery'))
    $ all_menus[drunk_details.saved_variables["day1_evening_map_menu"].id].hide_specific_choice(default_room_text('garage'))
    $ all_menus[drunk_details.saved_variables["day1_evening_map_menu"].id].hide_specific_choice(default_room_text('gun_room'))

    $ change_room('basement_stairs')

    """
    There is a narrow staircase at the back of the house, going down.

    That is where the kitchens will be.

    And where there is a kitchen, there is a cellar.

    I take the first step with great care, one hand on the wall.

    I have not reached the third when somebody comes up the other way.
    """

    footman """
    Good evening, sir.

    May I help you with something?
    """

    """
    It is the footman.

    He does not move aside.

    He simply stands there, two steps below me, which somehow makes him taller.
    """

    drunk """
    Oh, I am fine, thank you.

    I am merely having a look around.
    """

    footman """
    I'm afraid the stairs are for the staff, sir.

    Perhaps you would care to join the others in the billiard room.
    """

    drunk """
    Right. Perhaps I shall.

    Thank you.
    """

    footman """
    Very good, sir.
    """

    return


# ------------------------------------
#   GROUND FLOOR
# ------------------------------------
label drunk_day1_evening_tea_room:

    $ change_room('tea_room')

    """
    The tea room.

    The glasses are gone, and so is the tray of drinks in the corner.

    Not a drop left behind.

    I sit down on the couch for a moment.

    It is very comfortable.

    If I close my eyes now, I won't wake until breakfast.

    I get up before that happens.
    """

    return


# Empty, and every bottle cleared away
label drunk_day1_evening_dining_room:

    $ change_room('dining_room')

    """
    The long table is empty and the candles are out.

    I walk along the chairs to my own place, near the head of the table.

    My glass has gone, naturally.

    Not much else to see here.
    """

    return


label drunk_day1_evening_garden:

    $ change_room('manor_garden')

    play sound thunder

    """
    I open the garden door and step outside.

    The rain hits me at once, and the wind throws it in my face.

    It is cold enough to take my breath away.

    Cold weather has always sobered me up and for a moment, everything is very clear.

    The letter. The doctor. Eleanor.

    I stand there trying to think of my next move.

    Then the cold gets the better of me.

    I go back inside and drip all over Lady Claythorn's floor.
    """

    return


label drunk_day1_evening_entrance_hall:

    $ change_room('entrance_hall')

    """
    The great hall is empty.

    From the billiard room, I can hear voices and the click of the balls.

    That is clearly where the action is tonight.
    """

    return


# A footman's livery on its peg (broken_day1_evening_servant_stairs).
# He is the son of a cook: he knows this sort of stair.
label drunk_day1_evening_servant_stairs:

    $ change_room('servant_stairs')

    """
    A plain door, set into the panelling, with no moulding round it.

    Behind it, a narrow stair, bare boards, and a smell of coal and boot polish.

    The servants' stair.

    I know this sort of stair.

    My mother went up and down one very like it all day long, whenever she was not at the stove.

    I used to sit on the bottom step and wait for her.

    A footman's livery hangs on a peg by the door.

    I touch the sleeve.

    Good cloth. Better than the suit I wore for my first case.

    The footman, at least, has kept his position.

    I close the door quietly, the way my mother taught me to.
    """

    return


label drunk_day1_evening_portrait_gallery:

    $ change_room('portrait_gallery')

    """
    A long gallery of portraits.

    Claythorns, I suppose, generation after generation of them.

    Men in armour, men in wigs, men with dogs.

    Every one of them looks down at me as if I had come to sweep the chimney.

    I know that look.

    I see it on the bench every time I stand up to speak.
    """

    drunk """
    Good evening, gentlemen.

    Ladies.

    Please, don't get up.
    """

    """
    None of them does.

    I make a little bow and nearly lose my balance.

    The gentleman with the dogs does not look amused.
    """

    return


# The genealogy left open at Claythorn (host_day1_evening_library), too
# small to read in his state. 'The Tenant of Wildfell Hall', Eleanor's
# book (the doctor's library TODO). Then he dozes off in an armchair (20 min).
label drunk_day1_evening_library:

    $ change_room('library')

    """
    A library, and a good one.

    Shelves up to the ceiling, and a ladder on rails to reach the top.

    A heavy book lies open on the table.

    A dictionary of the landed gentry, open at the page for Claythorn.

    I bend over it and try to read.

    The print is very small, and it will not keep still.

    Earls and daughters and dates, swimming about the page.

    I give up and leave the book as I found it.

    On a lower shelf, a title catches my eye.

    'The Tenant of Wildfell Hall.'

    Eleanor's book.

    She read it the last winter, in bed, with the lamp turned down.

    She tried to tell me the story once.

    A woman who runs away from a husband who drinks.

    I told her it sounded very unlikely.

    I take it off the shelf and weigh it in my hand.

    Then I put it back.

    I have a fair idea how it ends.

    There is an armchair by the fire.

    I sit down in it, only to rest my legs.
    """

    call wait_screen_transition()

    play sound clock

    """
    The clock on the mantelpiece chimes.

    I open my eyes.

    The fire is lower than it was.

    I have no idea how long I have been sitting here.

    Long enough, in any case.

    I get up and leave before the armchair can claim me for the night.
    """

    return


# ------------------------------------
#   BEDROOMS
#   He does not knock, he does not think, he tries the handle.
#   Locked: Harring, Moody, Miss Marsh, Doctor Baldwin, Captain Sinha.
#   Open: Miss Baxter (in her room for the night), and Lady Claythorn's,
#   which he goes into on purpose: empty until the maid comes in to turn
#   down the bed, and 'the wrong door' is only what he tells her
#   (etiquette_book).
#   Either one -> unfit_behaviour.
# ------------------------------------
label drunk_day1_evening_bedroom_locked:

    $ change_room('bedrooms_hallway')

    play sound door_rattling

    $ drunk_details.saved_variables["day1_evening_doors_tried"] += 1

    if drunk_details.saved_variables["day1_evening_doors_tried"] == 1:

        """
        I take hold of the handle and turn it.

        Nothing.

        I turn it the other way, harder.

        Still nothing.

        Locked.

        Who locks a door in a country house?
        """

    elif drunk_details.saved_variables["day1_evening_doors_tried"] == 2:

        """
        I try the handle.

        Locked, this one as well.

        They are a suspicious lot in this house.
        """

    else:

        """
        Locked.

        Of course it is locked.

        They are all locked.
        """

    return


label drunk_day1_evening_bedroom_lad:

    call drunk_day1_evening_bedroom_locked

    return


label drunk_day1_evening_bedroom_broken:

    call drunk_day1_evening_bedroom_locked

    return


label drunk_day1_evening_bedroom_nurse:

    call drunk_day1_evening_bedroom_locked

    return


label drunk_day1_evening_bedroom_captain:

    call drunk_day1_evening_bedroom_locked

    return


label drunk_day1_evening_bedroom_doctor:

    call drunk_day1_evening_bedroom_locked

    return


# Miss Baxter, in her room for the night (she answers the door in the
# doctor's and the nurse's paths, doctor_bedroom_psychic_evening)
label drunk_day1_evening_bedroom_psychic:

    $ change_room('bedrooms_hallway')

    """
    I take hold of the handle and turn it.

    To my surprise, it gives.
    """

    play sound door_open

    $ change_room('bedroom_psychic')

    """
    The room is warm and lit by a single lamp.

    There is a lady at the dressing table, in her dressing gown, with her hair down over her shoulders.

    She turns towards me.
    """

    psychic angry """
    Mr Manning!

    Have you lost your manners entirely this evening, along with your sobriety?

    Who gave you permission to enter someone else's room without knocking?
    """

    drunk """
    I... ah.

    This is not my room.
    """

    psychic """
    It most certainly is not.
    """

    drunk """
    No.

    No, I see that now.

    My apologies, madam.

    The doors. They all look the same, you see.

    All these damn kings' names.
    """

    psychic """
    The rooms are not the problem here, Mr Manning, as you should be well aware.

    Please go back to your room. You clearly need some sleep.
    """

    drunk """
    Of course, I am... I am sorry.
    """

    $ change_room('bedrooms_hallway')

    play sound door_shut

    """
    I retreat into the hallway and she shuts the door behind me.

    A key turns in the lock at once.

    I stand there for a moment, staring at the door.

    I suspect the whole house will hear of this at breakfast.

    I also notice that I am not as ashamed as I ought to be.

    That will come tomorrow, I expect.
    """

    $ drunk_details.threads.unlock('unfit_behaviour')

    return


label drunk_day1_evening_bedroom_host:

    $ change_room('bedrooms_hallway')
    
    """
    I turn the handle. It gives without the slightest resistance.
    """

    play sound door_open

    $ change_room('bedroom_host')

    """
    There is nobody here.

    The room is twice the size of mine, with silk on the walls and a fire laid in the grate.

    Lady Claythorn's own room, I should think.

    I close the door behind me, very gently.

    I look about the room, with no particular aim in mind.

    Then I stop in front of her writing desk.

    There is a sheet of paper on it, written out in a careful hand.

    'Welcome, everyone. My apologies for keeping you waiting.'

    The speech from dinner.

    She has gone over it in pencil, here and there, a word struck out and another put in.

    But the corrections are in a different hand.

    It looks as though somebody wrote the speech for her, and she corrected it afterwards.

    Strange.

    For good measure, I try to recall the hand of the letter I found in my room.

    So far as I can tell, it matches neither of them.

    So it seems Lady Claythorn is not the one who warned me about the doctor.

    Interesting.
    """

    #TODO: very subtle clue? (like flowers next to harring bed)

    """
    Then I notice, next to the speech, a small book bound in red cloth.

    I pick it up and turn it to the lamp.

    'Manners and Rules of Good Society, by a Member of the Aristocracy.'

    I know that book.

    Eleanor bought me a copy, the year I was called to the Bar.

    We were young and full of ourselves, and we were quite certain we would rise in the world.

    'It would be good to know what to do if the King invites us,' she said.

    She was laughing, but she meant it, a little.

    And I read it, cover to cover.

    How to leave a card, how to address a bishop, which fork to use for the fish.

    It was a book for people like me.

    People who were not raised to it, and who had to learn from a book what the others learnt in the nursery.
    """

    $ drunk_details.description_hidden.unlock('status')

    """
    But nobody born to a house like this one would ever need it.

    And yet here it is, on Lady Claythorn's desk.

    Well thumbed, too.

    There is a slip of paper marking the chapter on dinner parties.

    Odd.

    That is odd.
    """
    
    $ drunk_details.observations.unlock('etiquette_book')


    play sound door_open

    """
    Behind me, the door opens.

    I put the book down on the desk, a little too quickly.

    There is a girl in a black dress and a white apron in the doorway, with a warming pan in her hands.

    She jumps when she sees me and nearly drops it.
    """

    maid """
    Sir!

    You cannot be in here, sir. This is her ladyship's room.
    """

    drunk """
    Is it?

    I am sorry, I was looking for my room and lost myself.

    This house is rather bigger than I am used to.
    """

    maid """
    Your room is the next door along, sir.

    Please, you must go now.

    If her ladyship comes up and finds a gentleman in here...
    """

    drunk """
    Quite. Quite right.

    Wouldn't do. Would not do at all.

    Good night to you, my dear.

    Next door along. I shall remember that.
    """

    $ change_room('bedrooms_hallway')

    play sound door_shut

    """
    I back out of the room and close the door.

    I hear her let out her breath on the other side.

    No doubt Lady Claythorn will hear all about it before the night is out.
    """

    $ drunk_details.threads.unlock('unfit_behaviour')

    return


# ------------------------------------
#   ATTIC (locked)
# ------------------------------------
label drunk_day1_evening_attic_default:

    $ all_menus[drunk_details.saved_variables["day1_evening_map_menu"].id].hide_specific_choice(default_room_text('storage'))
    $ all_menus[drunk_details.saved_variables["day1_evening_map_menu"].id].hide_specific_choice(default_room_text('males_room'))
    $ all_menus[drunk_details.saved_variables["day1_evening_map_menu"].id].hide_specific_choice(default_room_text('females_room'))
    $ all_menus[drunk_details.saved_variables["day1_evening_map_menu"].id].hide_specific_choice(default_room_text('attic_butler_room'))

    $ change_room("attic_hallway")

    # TODO add dialogs
    #   - Every door locked (play sound door_locked)

    return
