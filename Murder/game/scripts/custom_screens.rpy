screen current_time:
    modal False

    # Clock Background
    image "images/ui/clock/clock_2_small_new.png":
        xoffset 30
        yoffset -30

    # Clock Needles
    add "images/ui/clock/clock_hours.png" at rotate_hours(hours_angle)
    add "images/ui/clock/clock_minutes.png" at rotate_minutes(minutes_angle)

    # Plaque with texts
    frame:
        background "images/ui/clock/clock_plaque.png"
        xoffset 55
        yoffset 190
        # Picture Above plaque
        # xoffset 215
        # yoffset 130
        xsize 150

        text current_day.upper() + ", " + current_period:
            xalign 0.5
            yoffset 10
            size 16
            color gui.clock_plaque_text_color
            font gui.clock_text_font
            bold True

        text current_character.real_name:
            xalign 0.5
            yoffset 45
            size 16
            color gui.clock_plaque_text_color
            font gui.clock_text_font
            bold True

transform rotate_hours( angle = 0 ):
    xoffset -16
    yoffset -45
    linear show_hours_movement rotate angle 

transform rotate_minutes( angle = 0 ):
    xoffset -16
    yoffset -45
    linear show_minutes_movement rotate angle 

# WAIT in the same room
label wait_screen_transition():
    
    scene black_background with dissolve

    pause 1

    $ renpy.scene()
    $ renpy.show(resolve_room_image(current_room))
    $ renpy.with_statement(dissolve)

    return 

# BLACK transition
label black_screen_transition(display_text="", display_text_2 = None, is_fast=False):
    if not renpy.is_in_test():
        if is_fast:
            scene black_background
        else:
            scene black_background with irisin

        show screen centered_text(display_text, display_text_2)
        play sound gong
        pause 4.0
        hide screen centered_text
    return 


# Death transition
label death_screen_transition:
    hide screen current_time
    hide screen in_game_menu_btn

    scene black_background with wipedown
    show screen centered_text("You are Dead")
    play sound gong
    pause 5.0
    
    return

label survive_screen_transition:
    scene black_background with wipeup
    show screen centered_text("You Survived")
    play sound gong
    pause 5.0

    return

screen centered_text(display_text, display_text_2 = None):
    vbox:
        xalign 0.5 
        yalign 0.5
        if display_text:
            text display_text:
                xalign 0.5 
                yalign 0.5
                font gui.transition_top_text_font
                size gui.transition_top_text_size
        if display_text_2:
            text display_text_2:
                xalign 0.5 
                yalign 0.5
                yoffset 20
                font gui.transition_bottom_text_font
                size gui.transition_bottom_text_size

screen in_game_menu_btn:
    modal False
    zorder 1000
    style_prefix "confirm"  # TODO use own style
    frame:
        xalign 1.0
        yalign 0.0
        xoffset -30
        yoffset 30
        ypadding 0
        xpadding 0
        textbutton _("Menu") action ShowMenu(last_menu_screen):
            xminimum 200  # Adjust these values as needed
            yminimum 80

# Screens where the corner overlays (version label, Report button) make way
init python:
    def overlay_ui_hidden():
        for overlay_hide_screen in ("progress", "progress_details", "manor_map", "in_game_map_menu"):
            if renpy.get_screen(overlay_hide_screen):
                return True
        return False

screen version_screen:
    if not overlay_ui_hidden():
        modal False
        zorder 1000
        style_prefix "confirm"  # TODO use own style
        frame:
            xalign 1.0
            yalign 1.0
            xoffset 0
            yoffset 0
            ypadding 0
            xpadding 0
            # Clicking exports a transcript - developer convenience only, players
            # just see the version label.
            textbutton "Demo version:" + config.version:
                action (Function(export_transcript) if config.developer else NullAction())
                xminimum 200  # Adjust these values as needed
                yminimum 80
                text_size 18

init python:
    config.overlay_screens.append("version_screen")

# TEMPORARY test switch: hides every drunk effect (scene wobble, dialogue
# wobble, drunk map) while keeping drunk_mode itself, so the story is
# unchanged. Shown whenever drunk_mode is on, remembered across restarts.
screen drunk_toggle_screen:
    if drunk_mode and not renpy.get_screen("bug_report_modal"):
        modal False
        zorder 1000
        style_prefix "confirm"  # TODO use own style
        frame:
            xalign 1.0
            yalign 0.0
            xoffset -30
            # Under the Report BUG button, or in its slot when it is hidden (map, progress)
            yoffset (130 if overlay_ui_hidden() else 230)
            ypadding 0
            xpadding 0
            textbutton ("Drunk mode: OFF" if persistent.drunk_effects_off else "Drunk mode: ON"):
                xminimum 200
                yminimum 80
                # Real pointer, even over the drunk map where it is hidden
                mouse "hover"
                action [ToggleField(persistent, "drunk_effects_off"), Function(refresh_drunk_layer)]

init python:
    config.overlay_screens.append("drunk_toggle_screen")

screen debug_screen:
    modal False
    zorder 1000
    style_prefix "confirm"  # TODO use own style
    frame:
        xalign 0.0
        yalign 1.0
        xoffset 0
        yoffset 0
        ypadding 0
        xpadding 0
        textbutton "Time left:" + str(time_left) + "\nChapter:" + current_chapter:
        # textbutton "Time left:" + str(time_left) + "\nChapter:" + current_chapter + "\nSubmenu(nurse_generic_other_guests_menu):" + str(all_menus['nurse_generic_menu_doctor'].choices[6].already_chosen) :
            # action Function(export_choices_to_file, all_choices)
            action Function(export_transcript)
            xminimum 200  # Adjust these values as needed
            yminimum 80
            text_size 18

# simple empty
label generic_cancel:
    return

screen custom_key_listener():
    # Replace the standard call to menu with one with the latest screen as parameter
    key "K_ESCAPE" action ShowMenu(last_menu_screen)
    key "K_MENU" action ShowMenu(last_menu_screen)
    key "K_PAUSE" action ShowMenu(last_menu_screen)
    key "mouseup_3" action ShowMenu(last_menu_screen)
    # Shortcuts match the navigation buttons: each screen only becomes
    # reachable once its tutorial has introduced it (see screen navigation).
    if seen_tutorial_map:
        key "K_m" action [SetVariable("last_menu_screen", "manor_map"), ShowMenu("manor_map")]
    if seen_tutorial_progress:
        key "K_p" action [SetVariable("last_menu_screen", "progress"), ShowMenu("progress")]
        key "K_c" action [SetVariable("last_menu_screen", "characters"), ShowMenu("characters")]
    

# The standard choice menu is replaced with this one to be able to make easy changes to menu
screen custom_choice(custom_menu):

    style_prefix "choice"

    vbox:
        for idx, choice in enumerate(custom_menu.choices):

            if choice.is_valid():

                # Add the icons based on markers
                if "{{intuition}}" in choice.text:
                    $ btn_text = choice.text.replace("{{intuition}}", "") + " {image=images/ui/intuition_icon.png}"
                elif "{{observation}}" in choice.text:
                    $ btn_text = choice.text.replace("{{observation}}", "") + " {image=images/ui/observation_icon.png}"
                elif "{{object}}" in choice.text:
                    $ btn_text = choice.text.replace("{{object}}", "") + " {image=images/ui/objects_icon.png}"
                else:
                    $ btn_text = choice.text
                
                if not seen_tutorial_icon and "image=images" in btn_text:
                    $ btn_text = btn_text + "\n{color=#DBB100}{font=gui/font/Redressed.ttf}{i} (Tutorial) An icon means this choice is dependant on previous choices{/i}{/font}{/color}"

                if choice.is_already_chosen():
                    textbutton btn_text:
                        mouse "hover"
                        if not seen_tutorial_already_chosen:
                            action [ SetVariable("show_tutorial_already_chosen", True), Return(idx) ]
                        else:
                            action Return(idx)
                        text_color gui.insensitive_color
                else:
                    if not seen_tutorial_icon and "image=images" in btn_text:
                        textbutton btn_text:
                            mouse "hover" 
                            action [ SetVariable("seen_tutorial_icon", True), Return(idx) ]
                    else:
                        textbutton btn_text:
                            mouse "hover" 
                            action Return(idx)


transform blink_skip:
    alpha 1.0
    linear 0.5 alpha 0.25
    linear 0.5 alpha 1.0
    repeat

screen skip_hint():
    # Show only if:
    #   – this line has been seen before
    if renpy.is_seen() or show_skip_hint_for_tutorial:
        add "images/ui/skip_button.png" at blink_skip align (0.15, 0.4)   # top‑right


# Drunk Mode
init python:
    # Base drunk text style derived from say dialogue.
    style.drunk_dialogue = Style(style.say_dialogue)
    # Slightly larger for readability when wobbling.
    style.drunk_dialogue.size = style.say_dialogue.size + 1

    # Faux-blur: multiple soft outlines in the same color with low alpha.
    # (Adjust for your theme; these assume light text on dark window.)
    style.drunk_dialogue.outlines = [
        (1, "#FFFFFF40", 0, 0),
        (2, "#FFFFFF30", 0, 0),
        (3, "#FFFFFF20", 0, 0),
    ]

    # Wobble dials per strength: 1 = slight, 2 = average, 3 = huge.
    # shift = drift in pixels, sway = rotation in degrees, *_time = seconds per swing.
    # zoom overscans the layer so the rotated edges never show: it must cover
    # cos(sway) + 16/9 * sin(sway) + 2 * shift_y / 1080 (about 1.02, 1.04, 1.11).
    DRUNK_WOBBLE_LEVELS = {
        1: dict(zoom=1.04, shift_x=3, shift_y=1.5, shift_time=1.6, sway=0.5, sway_time=1.7, text_x=1, text_y=0.5),
        2: dict(zoom=1.10, shift_x=6, shift_y=3, shift_time=1.2, sway=1.2, sway_time=1.3, text_x=2, text_y=1),
        3: dict(zoom=1.14, shift_x=16, shift_y=8, shift_time=1.6, sway=3.0, sway_time=1.9, text_x=4, text_y=2),
    }

    # With the test switch off, the wobbles keep their timings but move by
    # nothing, so a bare "show layer master at drunk_wobble_layer" in a
    # script is harmless too
    DRUNK_WOBBLE_STILL = dict(zoom=1.0, shift_x=0, shift_y=0, sway=0, text_x=0, text_y=0)

    def drunk_dial(strength, name):
        # strength None follows drunk_strength, so a bare
        # "show layer master at drunk_wobble_layer" matches what change_room applies.
        if persistent.drunk_effects_off and name in DRUNK_WOBBLE_STILL:
            return DRUNK_WOBBLE_STILL[name]
        return DRUNK_WOBBLE_LEVELS[strength or store.drunk_strength][name]

transform drunk_wobble_layer(strength=None):
    subpixel True

    # Place the layer's centre on the screen's centre
    xpos 0.5
    ypos 0.5
    xanchor 0.5
    yanchor 0.5

    # Rotate/offset around that centre and overscan to hide edges
    zoom (drunk_dial(strength, "zoom"))
    parallel:
        linear (drunk_dial(strength, "shift_time")) xoffset (drunk_dial(strength, "shift_x")) yoffset (-drunk_dial(strength, "shift_y"))
        linear (drunk_dial(strength, "shift_time")) xoffset (-drunk_dial(strength, "shift_x")) yoffset (drunk_dial(strength, "shift_y"))
        repeat
    parallel:
        linear (drunk_dial(strength, "sway_time")) rotate (drunk_dial(strength, "sway"))
        linear (drunk_dial(strength, "sway_time")) rotate (-drunk_dial(strength, "sway"))
        repeat

# Drunk map (in_game_map_menu while drunk_mode is on)
init python:
    import math

    # Dials per strength, same scale as DRUNK_WOBBLE_LEVELS.
    # cursor_follow = how fast the drawn pointer catches up with the real one (higher = tighter),
    # cursor_wander = pixels the drawn pointer drifts around even when the mouse is still,
    # sway_* = drift of the whole map in pixels / seconds per swing,
    # ghost_* = the double-vision copy: drift in pixels, opacity, seconds per swing.
    DRUNK_MAP_LEVELS = {
        1: dict(cursor_follow=6.0, cursor_wander=5, sway_x=5, sway_y=3, sway_time=1.5, ghost_x=8, ghost_y=4, ghost_alpha=0.25, ghost_time=1.3),
        2: dict(cursor_follow=4.0, cursor_wander=10, sway_x=10, sway_y=6, sway_time=1.3, ghost_x=16, ghost_y=8, ghost_alpha=0.35, ghost_time=1.1),
        3: dict(cursor_follow=2.5, cursor_wander=18, sway_x=20, sway_y=12, sway_time=1.6, ghost_x=28, ghost_y=14, ghost_alpha=0.45, ghost_time=1.4),
    }

    def drunk_map_dial(strength, name):
        return DRUNK_MAP_LEVELS[strength or store.drunk_strength][name]

    def drunk_map_sway_at():
        # "at" list for the map block: sways only while drunk
        return [drunk_map_sway()] if drunk_effects_shown() else []

    class DrunkCursor(renpy.Displayable):
        """
        Full-screen layer drawing a pointer that trails behind the real
        (hidden) mouse and wanders on its own. Clicks still land where the
        real mouse is, so the player has to aim where Manning's hand will be.
        """

        # (image, hotspot x, hotspot y), same as config.mouse
        CURSORS = {
            False: ("images/ui/default-cursor-icon.png", 4, 0),
            True: ("images/ui/hover-cursor-icon.png", 13, 0),
        }

        def __init__(self, strength=None, **kwargs):
            super(DrunkCursor, self).__init__(**kwargs)
            self.strength = strength
            self.hovering = False
            self.pos = None
            self.last_st = None

        def render(self, width, height, st, at):
            rv = renpy.Render(width, height)

            mouse_x, mouse_y = renpy.get_mouse_pos()

            if self.pos is None or self.last_st is None or st < self.last_st:
                self.pos = (mouse_x, mouse_y)
            else:
                # Frame-rate independent easing towards the real mouse
                dt = min(st - self.last_st, 0.1)
                blend = 1.0 - math.exp(-drunk_map_dial(self.strength, "cursor_follow") * dt)
                self.pos = (
                    self.pos[0] + (mouse_x - self.pos[0]) * blend,
                    self.pos[1] + (mouse_y - self.pos[1]) * blend,
                )
            self.last_st = st

            # Slow uneven drift on top of the lag
            wander = drunk_map_dial(self.strength, "cursor_wander")
            x = self.pos[0] + wander * math.sin(st * 1.3)
            y = self.pos[1] + wander * 0.6 * math.sin(st * 2.1 + 1.0)

            image, hot_x, hot_y = self.CURSORS[bool(self.hovering)]
            cursor = renpy.render(renpy.displayable(image), width, height, st, at)
            rv.blit(cursor, (int(x - hot_x), int(y - hot_y)))

            renpy.redraw(self, 0)
            return rv

        def visit(self):
            return [renpy.displayable(c[0]) for c in self.CURSORS.values()]

transform drunk_map_sway(strength=None):
    subpixel True
    # Different periods on each axis so the map wanders rather than slides
    parallel:
        ease (drunk_map_dial(strength, "sway_time")) xoffset (drunk_map_dial(strength, "sway_x"))
        ease (drunk_map_dial(strength, "sway_time")) xoffset (-drunk_map_dial(strength, "sway_x"))
        repeat
    parallel:
        ease (drunk_map_dial(strength, "sway_time") * 1.37) yoffset (-drunk_map_dial(strength, "sway_y"))
        ease (drunk_map_dial(strength, "sway_time") * 1.37) yoffset (drunk_map_dial(strength, "sway_y"))
        repeat

transform drunk_map_ghost(strength=None):
    subpixel True
    alpha (drunk_map_dial(strength, "ghost_alpha"))
    # Mostly drifts to one side, like a second image that never quite lines up
    parallel:
        ease (drunk_map_dial(strength, "ghost_time")) xoffset (drunk_map_dial(strength, "ghost_x"))
        ease (drunk_map_dial(strength, "ghost_time")) xoffset (-drunk_map_dial(strength, "ghost_x") * 0.4)
        repeat
    parallel:
        ease (drunk_map_dial(strength, "ghost_time") * 1.6) yoffset (drunk_map_dial(strength, "ghost_y"))
        ease (drunk_map_dial(strength, "ghost_time") * 1.6) yoffset (-drunk_map_dial(strength, "ghost_y"))
        repeat

transform drunk_text_wobble(strength=None):
    subpixel True
    # Much gentler than the scene wobble
    parallel:
        linear 0.7 xoffset (drunk_dial(strength, "text_x"))
        linear 0.7 xoffset (-drunk_dial(strength, "text_x"))
        repeat
    parallel:
        linear 1.0 yoffset (-drunk_dial(strength, "text_y"))
        linear 1.0 yoffset (drunk_dial(strength, "text_y"))
        repeat