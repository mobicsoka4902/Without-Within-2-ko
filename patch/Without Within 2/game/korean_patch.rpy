# Without Within 2 비공식 한글패치 - build.py 로 자동 생성된 파일입니다. 직접 고치지 말고 번역 시트를 수정하세요.

init 999 python:
    config.language = "korean"
    # 메뉴 그림을 바꿨으므로 예전 버튼 조각 캐시(game/cache)를 쓰지 않는다
    config.imagemap_cache = False

init 1:
    screen preferences:

        tag menu

        window:
            style "gm_root"

        add "menu_bg_bw"

        imagemap:

            ground "assets/images/menu/options_ground.png"
            idle "assets/images/menu/options_idle.png"
            hover "assets/images/menu/options_hover.png"
            selected_idle "assets/images/menu/options_selected_idle.png"
            selected_hover "assets/images/menu/options_selected_hover.png"

            hotspot (455,165,300,75) action Preference("display", "window")
            hotspot (455,250,300,75) action Preference("display", "fullscreen")

            hotspot (885,160,300,75) action Preference("skip", "seen")
            hotspot (885,252,300,75) action Preference("skip", "all")

            bar pos (948,543) value Preference("music volume") style "pref_slider"
            bar pos (948,606) value Preference("sound volume") style "pref_slider"

            bar pos (518,543) value Preference("text speed") style "pref_slider"
            bar pos (518,609) value Preference("auto-forward time") style "pref_slider"

            hotspot (125,145,162,78) action Language(None)
            hotspot (125,233,162,78) action Language("chinese_traditional")
            hotspot (125,325,162,78) action Language("chinese_simplified")
            hotspot (125,413,162,78) action Language("korean")

            hotspot (45,501,327,85) action Return()
