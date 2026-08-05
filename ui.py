"""
ui.py

Handles all visual elements for Crypto Academy.

Responsible for:
- Terminal styling
- Banners
- Animations
- Progress bars
- Notifications
"""

import time
import os


# --------------------------------------------------
# TERMINAL HELPERS
# --------------------------------------------------

def clear():
    """
    Clear terminal screen.
    """

    os.system(
        "cls"
        if os.name == "nt"
        else
        "clear"
    )



def line():

    print(
        "=" * 45
    )



# --------------------------------------------------
# BANNERS
# --------------------------------------------------

def title():

    clear()

    print(r"""
==============================================

        🔐 CRYPTO ACADEMY 🔐

        Learn.
        Encrypt.
        Break Codes.

==============================================
""")


def mission_banner():

    print(r"""
==============================================
            🚨 NEW MISSION 🚨
==============================================
""")


def level_up(level):

    print(r"""
==============================================
             ⭐ LEVEL UP ⭐
==============================================
""")


    print(
        f"You reached Level {level}!"
    )



# --------------------------------------------------
# LOADING EFFECTS
# --------------------------------------------------

def loading(text="Loading"):

    print(
        text,
        end="",
        flush=True
    )


    for _ in range(3):

        time.sleep(
            0.4
        )

        print(
            ".",
            end="",
            flush=True
        )


    print()



def decrypt_animation():

    print(
        "\nDecrypting",
        end="",
        flush=True
    )


    for _ in range(4):

        time.sleep(
            0.3
        )

        print(
            "█",
            end="",
            flush=True
        )


    print()



# --------------------------------------------------
# PLAYER DISPLAY
# --------------------------------------------------

def player_card(player):

    line()


    print(
        f"🕵️ Agent: {player.name}"
    )

    print(
        f"🎖 Rank:  {player.rank()}"
    )

    print(
        f"⭐ Level: {player.level}"
    )

    print(
        f"⚡ XP:    {player.xp}"
    )

    print(
        f"🪙 Coins: {player.coins}"
    )


    line()



def progress_bar(current, maximum, size=20):

    if maximum <= 0:

        maximum = 1


    percent = current / maximum


    filled = int(
        size * percent
    )


    bar = (
        "█" * filled
        +
        "-" * (size-filled)
    )


    return (
        f"[{bar}] "
        f"{int(percent*100)}%"
    )



# --------------------------------------------------
# REWARDS
# --------------------------------------------------

def reward_screen(xp, coins):

    print("""
==============================================
              🎁 REWARDS
==============================================
""")


    print(
        f"⭐ +{xp} XP"
    )

    print(
        f"🪙 +{coins} Coins"
    )



def streak(streak):

    if streak < 2:

        return


    print(
        f"""
🔥 STREAK x{streak}!
"""
    )



# --------------------------------------------------
# ACHIEVEMENTS
# --------------------------------------------------

def achievement_unlock(name, description):

    print("""
==============================================
        🏆 ACHIEVEMENT UNLOCKED
==============================================
""")


    print(
        f"🏆 {name}"
    )

    print(
        description
    )

    print(
        "=============================================="
    )



# --------------------------------------------------
# CIPHER UNLOCK
# --------------------------------------------------

def cipher_unlock(cipher):

    print("""
==============================================
        🔓 NEW CIPHER DISCOVERED
==============================================
""")


    print(
        cipher
    )


    print(
        "=============================================="
    )



# --------------------------------------------------
# MENU
# --------------------------------------------------

def menu():

    print("""
1) Start Mission
2) View Stats
3) Achievements
4) Save Game
5) Delete Save
6) Quit
""")



# --------------------------------------------------
# ERROR / STATUS
# --------------------------------------------------

def success(message):

    print(
        f"\n✅ {message}"
    )



def error(message):

    print(
        f"\n❌ {message}"
    )



def info(message):

    print(
        f"\nℹ️ {message}"
    )



# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    title()

    loading(
        "Initializing crypto system"
    )


    mission_banner()


    decrypt_animation()


    reward_screen(
        50,
        20
    )


    achievement_unlock(
        "First Blood",
        "Solve your first cipher."
    )