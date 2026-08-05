import time
from player import Player
import questions
import save_system
import achievements
import ui

def title_screen():
    ui.title()
    ui.loading("Initializing crypto systems")

def tutorial(player):
    if player.total_questions() == 0:
        ui.info(
            """
Welcome Agent.
Your mission:

🔹 Learn classical ciphers
🔹 Master encryption concepts
🔹 Unlock advanced crypto systems

Begin with Caesar Cipher.
Good luck.
"""
        )

def main_menu(player):
    while True:
        ui.clear()
        ui.player_card(player)
        print("""
========================================
🔐 CRYPTO ACADEMY
========================================

1) Start Mission
2) View Stats
3) View Achievements
4) Save Game
5) Delete Save
6) Quit
""")
        choice = input("> ").strip()
        if choice == "1":
            mission(player)
        elif choice == "2":
            player.display_stats()
            input("\nENTER to return...")
        elif choice == "3":
            achievements.display_achievements(player)
            input("\nENTER to return...")
        elif choice == "4":
            save_system.save(player)
        elif choice == "5":
            confirm = input("Delete save? (yes/no): ").lower()
            if confirm == "yes":
                save_system.delete_save()
        elif choice == "6":
            ui.loading("Saving progress")
            save_system.save(player)
            ui.success("Goodbye Agent.")
            break
        else:
            ui.error("Invalid option.")

def mission(player):
    ui.mission_banner()
    ui.loading("Generating mission")
    question = questions.get_question(player)
    questions.print_question(question)
    start_time = time.time()
    answer = input("Your answer (A-D): ")
    elapsed = round(time.time() - start_time,2)
    if questions.check_answer(question,answer):
        ui.success("Cipher solved!")
        player.correct_answer()
        xp, coins = questions.rewards(player)
        if elapsed < 5:
            ui.info("⚡ Speed bonus activated!")
            xp += 10
            coins += 5
        old_ciphers = (player.ciphers_unlocked.copy())
        player.gain_xp(xp)
        player.gain_coins(coins)
        player.complete_mission()
        ui.reward_screen(xp,coins)
        ui.streak(player.current_streak)
        for cipher in player.ciphers_unlocked:
            if cipher not in old_ciphers:
                ui.cipher_unlock(cipher)

        unlocked = achievements.check_achievements(player)
        for achievement in unlocked:
            ui.achievement_unlock(achievement["name"],achievement["description"])
    else:
        ui.error("Cipher failed.")
        player.wrong_answer()
        correct = question["choices"][question["answer"]]
        print("\nCorrect answer:",correct)
        if "explanation" in question:
            print("\n📚 Lesson:")
            print(question["explanation"])
    save_system.autosave(player)
    input("\nPress ENTER to continue...")

def start_game():
    title_screen()
    player = save_system.load()
    tutorial(player)
    main_menu(player)

if __name__ == "__main__":
    start_game()