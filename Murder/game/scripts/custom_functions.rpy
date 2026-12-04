transform character_talking_left:
    xpos 250  
    ypos 520

transform character_talking_right:
    zoom 1.3
    xpos 1600  
    ypos 600

# TODO put in python function for consistency
label change_time(hours, minutes, phase = None, day = None, hide_minutes = False, chapter = None):

    python:
        if skip_clock_movement:
            show_minutes_movement = 0
            show_hours_movement = 0
        else:
            show_hours_movement = 3
            if hide_minutes:
                show_minutes_movement = 0
            else:
                show_minutes_movement = 3

        current_time =  time(hours,minutes,00)
        
        if phase:
            current_phase = phase

        if day:
            current_day =  day

        if chapter:

            if renpy.is_in_test():
                t = getattr(renpy.store, "test", None)
                if t and getattr(t, "autorunner", None) and t.autorunner.active:

                    ar = t.autorunner

                    # Preferred: stop when leaving the chapter the testcase is targeting
                    if ar.target_chapter is not None:
                        if chapter != ar.target_chapter:
                            ar.reached_new_chapter = chapter
                            export_transcript(False)
                            renpy.show_screen("test_end")
                            renpy.jump("test_end_pause")

                    # Fallback: old behavior (works only if first chapter sets chapter=)
                    else:
                        if ar.start_chapter is None:
                            ar.start_chapter = chapter
                        elif chapter != ar.start_chapter:
                            ar.reached_new_chapter = chapter
                            export_transcript(False)
                            renpy.show_screen("test_end")
                            renpy.jump("test_end_pause")
                
            # --- Add a visible "Chapter:" line to the Ren'Py log/history ---
            chapter_text = chapters_names[chapter]
            _history_list.append(ChoiceHistory("Chapter", chapter_text))
            _history_list.append(ChoiceHistory("Character", current_character.real_name))

            current_chapter = chapter

        # Compute for clock rotation
        current_hour = current_time.hour
        current_minutes = current_time.minute
        extra_rotation = 0
        if current_hour >= 12:
            current_period = "PM"
        else:
            current_period = "AM"
        
        if current_day == "Saturday":
            extra_rotation += 2
        elif current_day == "Sunday":
            extra_rotation += 4

        hours_angle = (360 * extra_rotation) + ((int(current_hour) * 60) + int(current_minutes))/2
        
        minutes_angle = (360 * (current_hour) ) + int(current_minutes) * 6 # + (360 * extra_rotation * 24) TOO fast?

    show screen current_time
    
    play clock "<from 0 to 3.0>audio/sound_effects/clock.ogg"

    $ skip_clock_movement = False

    return

label breakpoint:
    menu:
        "keep going":
            "DEBUG"

    return

# Smart music changes
init python:
    # Night runs from dusk to dawn on the in-game clock (Scottish autumn).
    # GOOd like this, but adapt some time (like after the hunt should start at 16)
    NIGHT_START_HOUR = 16
    NIGHT_END_HOUR = 6

    def is_night():
        hour = store.current_time.hour
        return hour >= NIGHT_START_HOUR or hour < NIGHT_END_HOUR

    def resolve_room_image(room_id):
        # 1. Time-independent scenes use a single _neutral image.
        if renpy.has_image(room_id + "_neutral"):
            return room_id + "_neutral"
        # 2. Time-of-day variants, decided by the in-game clock.
        if is_night():
            primary, secondary = "_night", "_day"
        else:
            primary, secondary = "_day", "_night"
        if renpy.has_image(room_id + primary):
            return room_id + primary
        if renpy.has_image(room_id + secondary):   # defensive fallback if one variant is missing
            return room_id + secondary
        # 3. Legacy / utility images with no suffix (black_background, india_young_captain, etc.)
        return room_id

    def change_room(new_room, transition = dissolve):
        global current_floor, selected_floor, current_room, previous_room

        if new_room == 'PREVIOUS':
            new_room = previous_room
        else:
            previous_room = current_room

        renpy.scene()
        renpy.show(resolve_room_image(new_room))

        refresh_drunk_layer()

        if transition:
            renpy.with_statement(transition)

        current_room = new_room
        for room in rooms:
            if new_room == room.id:
                current_floor = room.floor
                selected_floor = room.floor

        return

    def set_drunk_mode(strength):
        # 0 sobers up; 1 = slight wobble, 2 = average, 3 = huge.
        store.drunk_mode = strength > 0
        if store.drunk_mode:
            store.drunk_strength = strength
        refresh_drunk_layer()

    def drunk_effects_shown():
        # drunk_mode is the story state; persistent.drunk_effects_off is the
        # TEMPORARY test switch (drunk_toggle_screen) that hides every drunk
        # effect without touching it
        return store.drunk_mode and not persistent.drunk_effects_off

    def refresh_drunk_layer():
        # Puts the scene wobble on or off to match drunk_effects_shown()
        if drunk_effects_shown():
            renpy.show_layer_at(drunk_wobble_layer(store.drunk_strength), layer="master")
        else:
            renpy.show_layer_at([], layer="master")

    def play_music(music_style, start_song = 1, fadein_val = 5, fadeout_val = 5, loop_val = True):
        global current_music, previous_music, current_start_song, previous_start_song
        
        # Don't restart same music already in play
        if current_music == music_style:
            return 
        
        if music_style == 'PREVIOUS':
            current_music = previous_music
            current_start_song = previous_start_song
        else:
            previous_music = current_music
            previous_start_song = current_start_song
            current_music = music_style
            current_start_song = start_song

        if current_music != 'NONE':

                track_lists = dict()
                track_lists['upbeat'] = ['audio/music/upbeat_01.mp3', 'audio/music/upbeat_02.mp3', 'audio/music/upbeat_04.mp3']
                track_lists['chill'] = ['audio/music/chill_01.mp3', 'audio/music/chill_02.mp3', 'audio/music/chill_03.mp3']
                track_lists['sad'] = ['audio/music/sad_01.mp3', 'audio/music/sad_02.mp3', 'audio/music/sad_03.mp3']
                track_lists['mysterious'] = ['audio/music/mysterious_01.mp3', 'audio/music/mysterious_02.mp3', 'audio/music/mysterious_03.mp3','audio/music/Shadows in the Speakeasy.mp3']
                track_lists['scary'] = ['audio/music/scary_01.mp3','audio/music/scary_02.mp3', 'audio/music/scary_03.mp3']
                track_lists['boxer'] = ['audio/music/boxer_01.mp3']
                track_lists['danger'] = ['audio/music/danger_01.mp3', 'audio/music/danger_02.mp3']
                track_lists['danger_short'] = ['audio/music/danger_short.mp3']
                track_lists['end_credits'] = ['audio/music/end_credits.mp3']
                # New from producer.ai
                track_lists['mysterious_new'] = ['audio/music/Shadows in the Speakeasy.mp3']
                track_lists['captain'] = ['audio/music/Heritage of the Haveli.mp3']
                    
                if current_start_song == 1:
                    track_list_ordered = track_lists[current_music]
                elif current_start_song == 2:
                    track_list_ordered = track_lists[current_music][1:3] + [track_lists[current_music][0]]
                else:
                    track_list_ordered = [track_lists[current_music][2]] + track_lists[current_music][0:2]

                renpy.music.play(track_list_ordered, loop=loop_val, fadein=fadein_val, fadeout=fadeout_val)

        return
    
    def stop_music(fadeout_length = 5):
        global current_music, previous_music

        previous_music = current_music
        current_music = 'NONE'

        renpy.music.stop(fadeout=fadeout_length)

        return

    def export_choices_to_file(choices, tester_id=None):
        # ---- Build JSON payload ----
        data = {
            "tester_id": tester_id or "admin",
            "timestamp": datetime.now().isoformat(),
            "unlocked_threads": [],
            "choices": choices,
        }
        json_text = json.dumps(data, indent=2, ensure_ascii=False)
        ts = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        fname = f"choices_{data['tester_id']}_{ts}.json"
        game_dir = renpy.config.gamedir
        out_dir = os.path.join(game_dir, "tests", "testing_mode_choices")
        fpath = os.path.join(out_dir, fname)

        # ---- Desktop / mobile: write to disk ----
        if sys.platform != "emscripten":
            try:
                os.makedirs(out_dir, exist_ok=True)
                with open(fpath, "w", encoding="utf-8") as f:
                    f.write(json_text)
                renpy.notify(f"Exported to {fname}")
                renpy.notify("Saving to: " + os.path.abspath(fpath))
            except Exception as e:
                renpy.notify(f"Export failed: {e}")
            return

        # ---- Web build: run JS that triggers a download ----
        if renpy.emscripten:
            # Base-64 the JSON so we don’t worry about quoting/line-breaks.
            b64 = base64.b64encode(json_text.encode("utf-8")).decode("ascii")

            js = f"""
                (function () {{
                    var data = atob("{b64}");
                    var blob = new Blob([data], {{ type: 'application/json' }});
                    var a = document.createElement('a');
                    a.href = URL.createObjectURL(blob);
                    a.download = "{fname}";
                    document.body.appendChild(a);
                    a.click();
                    document.body.removeChild(a);
                }})();
            """

            renpy.emscripten.run_script(js)
            renpy.notify("Download started")

    # --------------------------------------------------------
    # Functions to save History/logs to a file after an ending
    # --------------------------------------------------------
    def _sanitize(fs_name):
        return re.sub(r'[<>:"/\\|?*\x00-\x1f]+', '_', str(fs_name)).strip() or "unnamed"

    def _transcript_lines():
        lines = []
        for h in renpy.store._history_list:
            what = renpy.filter_text_tags(h.what, allow=set()) if h.what else ""
            who  = h.who or ""
            if who:
                lines.append(u"{0}: {1}".format(who, what))
            else:
                lines.append(what)
        return lines

    def export_transcript(full=True, chapter_marker="Chapter:"):
        # """
        # Saves transcript to:
        #   <project>/testing_results/<current_character.text_id>/<current_chapter>/<text_id>__<chapter>__YYYYMMDD_HHMMSS.txt
        #
        # When running automated tests with a plan file, saves to the same
        # folder as the setup JSON, using its base name (e.g. setup_nurse_friday_afternoon_1.txt).
        #
        # Uses global vars:
        #   - current_character (must have .text_id)
        #   - current_chapter   (string)
        # """
        try:
            text_id = current_character.text_id
            chapter = current_chapter
            game_dir = renpy.config.gamedir

            # When in automated test mode, save alongside the setup JSON file
            plan_file = None
            if hasattr(store, "test") and hasattr(store.test, "autorunner"):
                plan_file = store.test.autorunner.plan_file

            if plan_file:
                # plan_file is relative to gamedir, e.g. "tests/nurse/0_friday_afternoon/setup_nurse_friday_afternoon_1.json"
                abs_plan = os.path.join(game_dir, plan_file)
                out_dir = os.path.dirname(abs_plan)
                base_name = os.path.splitext(os.path.basename(abs_plan))[0]
                fname = f"{base_name}.txt"
            else:
                # Get numeric order from chapters_names
                chapters_order = list(renpy.store.chapters_names.keys())
                chapter_index = chapters_order.index(renpy.store.current_chapter) if renpy.store.current_chapter in chapters_order else -1
                numbered_chapter = f"{chapter_index}_{_sanitize(renpy.store.current_chapter)}" if chapter_index >= 0 else _sanitize(renpy.store.current_chapter)

                out_dir = os.path.join(game_dir, "tests", "result", text_id, numbered_chapter)

                ts = datetime.now().strftime("%Y%m%d_%H%M%S")
                fname = f"{text_id}__{chapter}__{ts}.txt"

            os.makedirs(out_dir, exist_ok=True)

            lines = _transcript_lines()
            if not full:
                # Trim from the last occurrence of the chapter marker
                last_idx = -1
                for i, ln in enumerate(lines):
                    if chapter_marker in ln:
                        last_idx = i
                if last_idx != -1:
                    lines = lines[last_idx:]

            if lines:
                body = u"\n".join(lines)
                fpath = os.path.join(out_dir, fname)

                with open(fpath, "w", encoding="utf-8", newline="\n") as f:
                    f.write(body)

                renpy.notify(f"Transcript saved:\n{fname}")

            return

        except Exception as e:
            renpy.notify(f"Transcript export failed: {e}")
            return None


label start_again():

    hide screen centered_text

    # Reset menu options and level
    $ menu_level = -1
    $ selected_choice = [None, None, None, None, None]
    $ time_diff = [None, None, None, None, None]
    

    python:
        global has_been_restarted, current_character, current_storyline, current_checkpoint, all_menus

        # Change current character
        current_character = current_storyline

        has_been_restarted = True

        # Reset object, observation, choices...
        current_character.reset_information()

        if full_testing_mode and full_testing_mode_unlocked_threads:
            for thread in full_testing_mode_unlocked_threads:
                current_character.threads.unlock(thread, is_restart=True)
                item = current_character.threads.get_item(thread)
                if item:
                    item.discovered = True

        # re run objects and observations from checkpoint
        for item in current_checkpoint.objects:
            current_character.objects.unlock(item, True)
            # current_character.objects.unlock(item)

        for item in current_checkpoint.observations:
            current_character.observations.unlock(item, True)
            # current_character.observations.unlock(item)
        
        for item in current_checkpoint.important_choices:
            current_character.important_choices.unlock(item, True)
            # current_character.important_choices.unlock(item)

        # Reset the menus' hidden state to what it was at the checkpoint.
        # (already_chosen deliberately survives restarts: it greys choices the
        # player has tried in any earlier run.)
        checkpoint_menus_state = getattr(current_checkpoint, "menus_state", None)
        if checkpoint_menus_state is None:
            # Checkpoint from an older save: it carries full deep-copied menus
            # in .all_menus - convert them to the sparse snapshot form.
            legacy_menus = getattr(current_checkpoint, "all_menus", None)
            if legacy_menus:
                checkpoint_menus_state = {menu_id: capture_menu_state(menu) for menu_id, menu in legacy_menus.items()}

        for menu_id, menu in all_menus.items():
            menu.early_exit = False # Reset early_exit
            menu_state = (checkpoint_menus_state or {}).get(menu_id, {})
            for choice in menu.choices:
                choice_state = menu_state.get(menu_choice_state_key(choice))
                choice.hidden = choice_state[0] if choice_state else False

        current_character.saved_variables = copy_saved_variables(current_checkpoint.saved_variables)

        skip_clock_movement = True # Don't show move clock at first change time TODO NOT WORKING??

        stop_music(1)

        renpy.jump(current_checkpoint.label_id) 

    return

# TODO remove when game finished
label work_in_progress:

    # For tests: the story stops here, so end the test cleanly like an ending does.
    if renpy.is_in_test() and not ollama_autoplay:
        $ export_transcript(False)
        $ renpy.show_screen("test_end")
        jump test_end_pause

    # Full-game autoplay: the WIP wall is not terminal - log it and keep exploring
    # (stops only once every ending is reached or a safety cap trips).
    if ollama_autoplay:
        call ollama_autoplay_checkpoint("work_in_progress")

    hide screen current_time
    hide screen in_game_menu_btn

    scene black_background with wipedown
    show screen centered_text("The story is over for now.")
    play sound gong
    pause 2.0

    """
    You've reached to end of the story written so far.

    But don't worry, the rest of this game will be ready soon ! (or at some point in the future).
    """

    hide screen centered_text

    jump character_selection

label test_end_pause:
    # A dummy label to cleanly wait for the test framework and allow JumpOutException
    # without being trapped inside a python block.
    pause
    return