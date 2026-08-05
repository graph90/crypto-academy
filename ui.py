
import time
import os

def clear():
    os.system(
        "cls"
        if os.name == "nt"
        else
        "clear"
    )
def line():
    print("=" * 45)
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

def loading(text="Loading"):
    print(text,end="",flush=True)
    for _ in range(3):
        time.sleep(0.4)
        print(".",end="",flush=True)
    print()
def decrypt_animation():
    print("\nDecrypting",end="",flush=True)
    for _ in range(4):
        time.sleep(0.3)
        print("█",end="",flush=True)
    print()
def player_card(player):
    line()
    print(f"🕵️ Agent: {player.name}")
    print(f"🎖 Rank:  {player.rank()}")
    print(f"⭐ Level: {player.level}")
    print(f"⚡ XP:    {player.xp}")
    print(f"🪙 Coins: {player.coins}")
    line()

def progress_bar(current, maximum, size=20):
    if maximum <= 0:
        maximum = 1
    percent = current / maximum
    filled = int(size * percent)
    bar = ("█" * filled+"-" * (size-filled))
    return (f"[{bar}] "f"{int(percent*100)}%")

def reward_screen(xp, coins):
    print("""
==============================================
              🎁 REWARDS
==============================================
""")
    print(f"⭐ +{xp} XP")
    print(f"🪙 +{coins} Coins")

def streak(streak):
    if streak < 2:
        return
    print(f"""🔥 STREAK x{streak}!""")

def achievement_unlock(name, description):
    print("""
==============================================
        🏆 ACHIEVEMENT UNLOCKED
==============================================
""")
    print(f"🏆 {name}")
    print(description)
    print("==============================================")
def cipher_unlock(cipher):
    print("""
==============================================
        🔓 NEW CIPHER DISCOVERED
==============================================
""")
    print(cipher)
    print("==============================================")
def menu():
    print("""
1) Start Mission
2) View Stats
3) Achievements
4) Save Game
5) Delete Save
6) Quit
""")

def success(message):
    print(f"\n✅ {message}")

def error(message):
    print(f"\n❌ {message}")

def info(message):
    print(f"\nℹ️ {message}")
