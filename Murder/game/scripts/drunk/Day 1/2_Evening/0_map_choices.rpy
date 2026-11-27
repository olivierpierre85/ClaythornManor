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
            map_choice('tea_room', 'drunk_day1_evening_tea_room', 10),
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

    I am merely visiting the place.
    """

    footman """
    I'm afraid the stairs are for the staff, sir.

    Maybe you should join the others in the billiard room.

    There will be a choice of drinks there as well.
    """

    drunk """
    Right, maybe I should head there.

    Thank you.
    """

    footman """
    You are welcome, sir.
    """

    return


# ------------------------------------
#   GROUND FLOOR
# ------------------------------------
label drunk_day1_evening_tea_room:

    $ change_room('tea_room')

    # TODO add dialogs
    #   - Already put straight, the glasses gone (host_day1_evening_tea_room). The couch he slept on

    return


label drunk_day1_evening_dining_room:

    $ change_room('dining_room')

    # TODO add dialogs
    #   - The staff clearing the last of the dinner service

    return


label drunk_day1_evening_garden:

    $ change_room('manor_garden')

    # TODO add dialogs
    #   - Rain, and the wind getting up

    return


label drunk_day1_evening_entrance_hall:

    $ change_room('entrance_hall')

    # TODO add dialogs

    return


label drunk_day1_evening_servant_stairs:

    $ change_room('servant_stairs')

    # TODO add dialogs
    #   - A footman's livery on its peg (broken_day1_evening_servant_stairs)

    return


label drunk_day1_evening_portrait_gallery:

    $ change_room('portrait_gallery')

    # TODO add dialogs

    return


label drunk_day1_evening_library:

    $ change_room('library')

    # TODO add dialogs
    #   - The genealogy left open at Claythorn (host_day1_evening_library)

    return


# ------------------------------------
#   BEDROOMS
#   He does not knock, he does not think, he tries the handle.
#   Locked: Harring, Moody, Miss Marsh, Doctor Baldwin, Captain Sinha.
#   Open: Miss Baxter (in her room for the night), and Lady Claythorn's,
#   where the maid is turning down the bed. Either one -> unfit_behaviour.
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

    To my great surprise, it gives.
    """

    play sound door_open

    $ change_room('bedroom_psychic')

    """
    The room is warm and lit by a single lamp.

    There is a lady at the dressing table, in her dressing gown, with her hair down over her shoulders.

    Miss Baxter, from dinner.

    She is bent over a writing case.

    She shuts it the instant she sees me in the mirror, and turns round.
    """

    psychic """
    Mr Manning!

    Have you mislaid your manners entirely this evening, along with your sobriety?

    A gentleman knocks, sir. He waits to be bidden enter.

    He does not come blundering into a lady's chamber like a bull into a china shop!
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

    Too... too many flowers, for one thing.

    My apologies, madam.

    The doors. They all look the same, you see.

    All these kings.
    """

    psychic """
    Then I beg you to go and count your kings somewhere else, Mr Manning.

    And swiftly, before anyone sees you standing in my doorway.
    """

    """
    I retreat into the hallway and pull the door shut behind me.
    """

    play sound door_shut

    """
    A key turns in the lock at once.

    So now she locks it.

    I stand there for a moment, staring at the door.

    I suspect the whole house will hear of this at breakfast.

    I also notice that I am not as ashamed as I ought to be.

    That is the drink, I expect.

    Tomorrow I will be ashamed enough for both of us.
    """

    $ drunk_details.threads.unlock('unfit_behaviour')

    return


# Lady Claythorn's room, empty but for the maid turning down the bed
# (Lady Claythorn herself is about the house)
label drunk_day1_evening_bedroom_host:

    $ change_room('bedrooms_hallway')

    """
    I take hold of the handle and turn it.

    It opens.
    """

    play sound door_open

    $ change_room('bedroom_host')

    """
    This room is larger than mine.

    Much larger.

    There is a girl in a black dress and a white apron beside the bed, turning down the sheets.

    She jumps when she sees me and nearly drops the warming pan.
    """

    maid """
    Sir!

    You cannot come in here, sir. This is her ladyship's room.
    """

    drunk """
    Is it?

    It is a very fine room.

    Very fine.

    Much better than mine, I must say. Mine has broken glass under the bed.
    """

    maid """
    I am sure I could not say, sir.

    But you must go, please.

    If her ladyship comes up and finds a gentleman in here...
    """

    drunk """
    Quite. Quite right.

    Wouldn't do. Would not do at all.

    I was only looking for... for...
    """

    """
    For what, exactly?

    I have no idea.

    The girl waits, still holding the warming pan in front of her, as if she might have to use it.
    """

    drunk """
    Good night to you, my dear.
    """

    """
    I back out of the room and close the door.

    I hear her let out her breath on the other side.

    No doubt Lady Claythorn will hear all about it before the night is out.

    The gentleman who wandered into her bedroom.

    It will hardly be the first story of that kind told about me.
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
