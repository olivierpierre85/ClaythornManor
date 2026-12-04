# Moving buttons for map choice menu
transform map_button_left():
    subpixel True
    yalign 0.5
    xpos 20
    zoom 1.2
    linear 0.7 xpos 0
    linear 0.7 xpos 20
    repeat

transform map_button_right():
    subpixel True
    yalign 0.5
    xpos 0
    zoom 1.2
    linear 0.7 xpos 20
    linear 0.7 xpos 0 
    repeat

label init_map:
    define MIN_FLOOR = 0
    define MAX_FLOOR = 3

    # TODO replace by a nice loop or class
    python:
        # Full Map of the MANOR TODO no need to init each time
        
        # all rooms
        # 'attic_hallway', 'storage', 'males_room', 'females_room', 'attic_butler_room', 'bedrooms_hallway', 'bedroom_lad', 'bedroom_doctor', 'bedroom_captain', 'bedroom_psychic', 'bedroom_host', 'bedroom_drunk', 'bedroom_broken', 'bedroom_nurse', 'basement_stairs', 'library', 'tea_room', 'billiard_room', 'dining_room', 'garden', 'entrance_hall', 'portrait_gallery', 'kitchen', 'scullery', 'garage', 'gun_room'
        rooms = [
            # Attic
            Room(3, None,   'attic_hallway',         'Attic Hallway' ), # No area points so not a real destination

            Room(3, (194, 132, 196, 330),   'storage',         'Storage Room' ),
            Room(3, (581, 124, 186, 109),   'males_room',      'Male Servants Room' ), # TODO Extra livery?
            Room(3, (581, 241, 186, 112),   'females_room',     'Female Servants Room' ),
            Room(3, (581, 361, 186, 104),   'attic_butler_room',      'Butler\'s Room' ),
            # Bedrooms
            Room(2, None,   'bedrooms_hallway',         'Bedrooms Hallway' ), # No area points so not a real destination

            Room(2, (187, 124, 209, 97),   'bedroom_lad',         'William the Conqueror Bedroom' ), # (Lad)
            Room(2, (187, 221, 209, 86),   'bedroom_doctor',      'Edward II Bedroom'), # (doctor)
            Room(2, (187, 307, 209, 78),     'bedroom_captain',     'George I Bedroom'), # (captain)
            Room(2, (187, 385, 209, 90),     'bedroom_psychic',     'Elizabeth I Bedroom'), # (Psychic)

            Room(2, (574, 124, 198, 97),   'bedroom_host',        'Henry IV Bedroom'), #  (Host)
            Room(2, (574, 221, 198, 86),   'bedroom_drunk',       'George IV Bedroom'), #  (drunk)
            Room(2, (574, 307, 198, 78),   'bedroom_broken',      'Richard III Bedroom'), #  (broken)
            Room(2, (574, 385, 198, 90),   'bedroom_nurse',       'Queen Alexandra Bedroom'), # (nurse)

            # Room(2, (348 , 130, 253, 44),     'servant_stairs_2',          'Servant Stairs'),
            # Ground Floor
            Room(1, None,     'basement_stairs',          'Basement Stairs'),

            Room(1, (195, 290, 139, 177),   'library',          'Library'),
            Room(1, (195, 133, 139, 148),   'tea_room',         'Tea room'),
            Room(1, (616, 133, 151, 148),     'billiard_room',    'Billiard room'),
            Room(1, (616, 290, 151, 177),   'dining_room',      'Dining Room'),
            Room(1, (280, 490, 336, 70),     'manor_garden',           'Garden'),
            Room(1, (348, 284, 253, 183),     'entrance_hall',           'Entrance Hall'),
            Room(1, (348 , 130, 253, 44),     'servant_stairs',          'Servant Stairs'),
            Room(1, (348 , 185, 253, 90),     'portrait_gallery',          'Portrait Gallery'),
            # Basement
            Room(0, (197, 239, 217, 233),     'kitchen',          'Kitchen'),
            Room(0, (197, 129, 217, 102),   'scullery',         'Scullery'),
            Room(0, (601, 132, 172, 339),   'garage',           'Garage'),
            Room(0, (424, 340, 164, 136),     'gun_room',         'Gun room'), #TODO check in basement geniric?
            Room(0, (0, 0, 0, 0),     'black_background',         'Darkness'), # used or effect
        ]
        # TODO put in the ROOM class????? NOT if multiple info by room? Check at the end
        # (x, y) is the anchor point in the parchment margin: x=160 sits left
        # of the left outer wall (right-aligned), x=799 right of the right one
        # (left-aligned), with a small gap to the walls in both cases.
        # y is the vertical centre of the room's row. See map_annotations.
        map_information = [
            MapInfo('bedroom_psychic', 'Amelia Baxter',    2, (160, 430, 209, 90)),
            MapInfo('bedroom_lad',     'Ted Harring',      2, (160, 172, 209, 97)),
            MapInfo('bedroom_broken',  'Thomas Moody',     2, (799, 346, 198, 78)),
            MapInfo('bedroom_host',    'Lady Claythorn',   2, (799, 172, 198, 97)),
            MapInfo('bedroom_captain', 'Sushil Sinha',     2, (160, 346, 209, 78)),
            MapInfo('bedroom_doctor',  'Daniel Baldwin',   2, (160, 264, 209, 86)),
            MapInfo('bedroom_drunk',  'Samuel Manning',   2, (799, 264, 198, 86)),
            MapInfo('bedroom_nurse',  'Rosalind Marsh',   2, (799, 430, 198, 90)),

            MapInfo('bedroom_footman',  'Andrew',   3, (799, 178, 186, 109)),
        ]

    call change_floor(1) # ground floor

    return

init python:
    
    def unlock_map(room):
        global seen_tutorial_map
        for info in map_information:
            if info.id == room and not info.active:
                info.active = True
                if not hide_notifications:
                    # Clicking the notification opens the manor map
                    show_notify_link("You have written new information on the map.", "manor_map")
                    renpy.play("audio/sound_effects/writing_short.ogg", "sound")

        if not seen_tutorial_map:
            seen_tutorial_map = True
            renpy.call('tutorial_map')
        return

    def is_unlock_map(room):
        for info in map_information:
            if info.id == room:
                return info.active

        return False

label change_floor(floor):
    # 0 = basement
    # 1 = Ground Floor
    # 2 = Bedrooms
    # 3 = Attic /..???? 
    $ current_floor = floor
    $ selected_floor = floor 

    return


# One arrow button for changing floors on the map screens. direction is -1
# (left, down a floor) or +1 (right, up a floor). When there is no further
# floor, a transparent spacer of the same size keeps the imagemap centred.
screen map_floor_arrow(direction, cursor="hover"):

    $ arrow_target = selected_floor + direction
    # arrow_side is screen-local, so it cannot be used in [bracket] image
    # interpolation (that resolves against the global store) - build the
    # full paths here instead.
    $ arrow_side = "left" if direction < 0 else "right"

    if MIN_FLOOR <= arrow_target and arrow_target <= MAX_FLOOR:
        imagebutton:
            mouse cursor
            idle "gui/button/page_button_{}_idle_bright.png".format(arrow_side)
            hover "gui/button/page_button_{}_hover.png".format(arrow_side)
            yalign 0.5
            xoffset 0
            action SetVariable("selected_floor", arrow_target) at (map_button_left if direction < 0 else map_button_right)
    else:
        # Same width as the arrow buttons (140px images at zoom 1.2 = 168px)
        # so the map never shifts on floors where an arrow disappears
        add Solid("#00000000", xsize=168, ysize=90) xpos 0 yalign 0.5


# Display of manor map in menu => Make it more like
screen manor_map:
    tag menu

    ## TODO OLPI Add a image of the map
    ## add text with explanation of previously visited rooms if needed
    use game_menu(_("Map of The Manor")):

        hbox:
            # Centre the framed map on the screen: content frame starts at
            # x=480, the left arrow slot is 168 wide (140px image at zoom 1.2)
            # and the gold frame adds 8px, so the framed block (976 wide) spans
            # 472..1448 and the map itself 480..1440 (screen centre).
            # Vertically the block sits below the overlay's swirl ornament
            # (which ends around y=290): top at 180+132 = 312.
            yoffset 132
            xoffset -176

            use map_floor_arrow(-1)

            use map_gold_frame:

                imagemap:
                    idle "images/ui/map/map_idle_[selected_floor].png"
                    hover "images/ui/map/map_hover_[selected_floor].png"
                    use map_annotations

            use map_floor_arrow(1)


# Golden painting frame drawn around the map, same style as the character
# side portraits and info cards. Sits outside the image via padding, so the
# imagemap hotspot coordinates are unaffected.
screen map_gold_frame():

    frame:
        background Frame("images/ui/map/map_gold_frame.png", 8, 8)
        padding (8, 8, 8, 8)

        transclude


# The names the player has written on the map (unlocked via unlock_map)
# The rooms are too small for the handwriting, so the names sit in the blank
# parchment margins: left-column rooms anchor against the left outer wall,
# right-column rooms against the right one, centred on their room's row.
screen map_annotations:

    for info in map_information:
        if info.floor == selected_floor and info.active:
                $ map_info_left_side = info.area_points[0] < 480
                text info.name.replace(' ', '\n'):
                    pos (info.area_points[0], info.area_points[1])
                    anchor ((1.0, 0.5) if map_info_left_side else (0.0, 0.5))
                    text_align (1.0 if map_info_left_side else 0.0)
                    size 18
                    # RockSalt has a very tall line height (43px at this size),
                    # pull the two lines of the name together
                    line_spacing -14
                    color gui.map_writing_color
                    font gui.map_writing_font

screen in_game_map_menu(timed_menu):

    modal True

    zorder 200

    # Copy of the confirm style (TODO change later properly to a map style)
    style_prefix "confirm"

    # Drunk map: the real pointer is hidden everywhere on this screen and
    # DrunkCursor (added last, on top) draws a lagging one instead
    default drunk_cursor = DrunkCursor()
    $ drunk_map_on = drunk_effects_shown()
    $ map_cursor = "drunk_hidden" if drunk_map_on else "hover"

    if drunk_map_on:
        # Invisible full-screen button behind everything, only there to hide
        # the pointer where no hotspot or arrow sets one
        button:
            xfill True
            yfill True
            background None
            keyboard_focus False
            action NullAction()
            mouse "drunk_hidden"

    python:
        ALREADY_TRIED_CHOICE = " (I already went there)"

        hotspots = []

        for room in rooms:
            if room.floor != selected_floor or not room.area_points:
                continue

            # Same matching rule as display_choices, so the room shown and
            # the choice executed always agree.
            choice = find_choice_for_room(timed_menu, room.id)

            if choice is not None:
                label = choice.text if not choice.hidden else ALREADY_TRIED_CHOICE
                new_hotspot = Hotspot(label, room.area_points, room.id, active=not choice.hidden)
                new_hotspot.already_chosen = choice.is_already_chosen()
            else:
                # No usable choice for this room - grey it out as already tried
                new_hotspot = Hotspot(ALREADY_TRIED_CHOICE, room.area_points, room.id, active=False)

            hotspots.append(new_hotspot)

    frame:
        vbox:
            xalign .5
            yalign .5
            spacing 45

            label "Where do you want to go?":
                style "confirm_prompt" # TODO specific styling
                text_size 46
                xalign 0.5

            hbox:
                # Whole map block sways while drunk (offsets only, so the
                # hotspots move with the picture and stay clickable)
                at drunk_map_sway_at()

                use map_floor_arrow(-1, map_cursor)

                use map_gold_frame:

                    fixed:
                        fit_first True

                        imagemap:
                            idle "images/ui/map/map_idle_[selected_floor].png"
                            hover "images/ui/map/map_hover_[selected_floor].png"
                            insensitive "images/ui/map/map_insensitive_[selected_floor].png"

                            for hot in hotspots:
                                hotspot (hot.area_points[0], hot.area_points[1], hot.area_points[2], hot.area_points[3]):
                                    if hot.active:
                                        if hot.already_chosen and not seen_tutorial_already_chosen_map:
                                            action [ SetVariable("show_tutorial_already_chosen_map", True), Return(hot.room) ]
                                        else:
                                            action Return(hot.room)
                                    else:
                                        action None
                                    tooltip hot
                                    mouse map_cursor

                            use map_annotations

                        # Double vision: a faint copy of the map drifting over the
                        # real one. Plain image, so it never takes the clicks.
                        if drunk_map_on:
                            add "images/ui/map/map_idle_{}.png".format(selected_floor) at drunk_map_ghost()

                use map_floor_arrow(1, map_cursor)

            # The hovered hotspot (if any) drives the caption under the map
            $ hovered_hotspot = GetTooltip()
            $ drunk_cursor.hovering = bool(hovered_hotspot)
            if hovered_hotspot:
                label hovered_hotspot.description:
                    yoffset -10
                    if hovered_hotspot.already_chosen:
                        text_color gui.accent_color
                    else:
                        text_color gui.highlight_color
                    text_size 46
                    xalign 0.5
            else:
                label "Click on a room to move there":
                    yoffset -10
                    text_color gui.highlight_color
                    text_size 46
                    xalign 0.5

    if drunk_map_on:
        add drunk_cursor

# Python classes
init -1 python:
    def default_room_text(room_id):
        for room in rooms:
            if room.id == room_id:
                # TODO if map unlock, show the name of the person, not the name of the room
                return room.name
        return "-"

    def map_choice(room, redirect, time_spent=10, **kwargs):
        """
        Shorthand for a map menu entry: the visible text is the room's
        default name and the room id doubles as the hotspot key. Any extra
        TimedMenuChoice argument (condition, early_exit, ...) passes through.
        """
        return TimedMenuChoice(default_room_text(room), redirect, time_spent, room=room, **kwargs)

    class Room:
        def __init__(
            self, 
            floor, 
            area_points, 
            id,
            name
        ):
            self.id = id
            self.name = name
            self.floor = floor
            self.area_points = area_points
    
    class MapInfo:
        def __init__(
            self, 
            id,
            name,
            floor, 
            area_points,
            active = False
        ):
            self.id = id
            self.name = name
            self.floor = floor
            self.area_points = area_points
            self.active = active

    class Hotspot:
        def __init__(
            self,
            description,
            area_points,
            room,
            active = True,
            already_chosen = False
        ):
            self.description = description
            self.area_points = area_points
            self.room = room
            self.active = active
            self.already_chosen = already_chosen

        # in_game_map_menu rebuilds a fresh hotspots list (fresh Hotspot
        # instances) on every screen redraw. Ren'Py's tooltip tracking
        # compares the old and new tooltip value to decide whether to call
        # renpy.restart_interaction() - without this, two instances
        # describing the same room are never equal, so every redraw looks
        # like a tooltip change and the game restarts the interaction
        # forever (100-restart safety abort) as soon as the mouse rests on
        # a hotspot.
        def __eq__(self, other):
            if not isinstance(other, Hotspot):
                return NotImplemented
            return (self.room, self.description, self.active, self.already_chosen) == (
                other.room, other.description, other.active, other.already_chosen)

        def __hash__(self):
            return hash((self.room, self.description, self.active, self.already_chosen))