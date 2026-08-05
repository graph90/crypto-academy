ACHIEVEMENTS = {
    "first_blood": {
        "name": "First Blood",
        "description": "Solve your first cipher.",
        "condition": lambda p: p.total_correct >= 1
    },
    "cipher_student": {
        "name": "Cipher Student",
        "description": "Solve 10 puzzles.",
        "condition": lambda p: p.total_correct >= 10
    },
    "cipher_master": {
        "name": "Cipher Master",
        "description": "Solve 100 puzzles.",
        "condition": lambda p: p.total_correct >= 100
    },
    "speed_demon": {
        "name": "Speed Demon",
        "description": "Get a 5 question streak.",
        "condition": lambda p: p.best_streak >= 5
    },
    "perfect_agent": {
        "name": "Perfect Agent",
        "description": "Reach 90% accuracy with 25+ questions.",
        "condition": lambda p: (
            p.total_correct >= 25
            and p.accuracy() >= 90
        )
    },
    "level_five": {
        "name": "Rising Cryptographer",
        "description": "Reach level 5.",
        "condition": lambda p: p.level >= 5
    },
    "coin_collector": {
        "name": "Coin Collector",
        "description": "Earn 500 crypto coins.",
        "condition": lambda p: p.coins >= 500
    },
    "streak_machine": {
        "name": "Streak Machine",
        "description": "Get a 10 question streak.",
        "condition": lambda p: p.best_streak >= 10
    }
}
def get_unlocked(player):
    if not hasattr(player, "achievements"):
        player.achievements = []
    return player.achievements

def check_achievements(player):
    unlocked = get_unlocked(player)
    new_unlocks = []
    for achievement_id, achievement in ACHIEVEMENTS.items():
        if achievement_id in unlocked:
            continue
        if achievement["condition"](player):
            unlocked.append(achievement_id)
            new_unlocks.append(achievement)
    return new_unlocks
def display_achievements(player):
    unlocked = get_unlocked(player)
    print("\n" + "=" * 45)
    print("🏆 ACHIEVEMENTS")
    print("=" * 45)

    if not unlocked:
        print("No achievements unlocked yet.")
        return

    for achievement_id in unlocked:
        achievement = ACHIEVEMENTS[achievement_id]
        print(f"\n🏆 {achievement['name']}")
        print(f"   {achievement['description']}")


def show_unlocks(new_unlocks):
    for achievement in new_unlocks:
        print("""
========================================
🏆 ACHIEVEMENT UNLOCKED!
========================================
""")

        print(achievement["name"])
        print(achievement["description"])

if __name__ == "__main__":
    from player import Player
    player = Player("Agent")
    player.total_correct = 1
    unlocks = check_achievements(player)
    show_unlocks(unlocks)
    display_achievements(player)