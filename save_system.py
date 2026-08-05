import json
import os
import shutil
from player import Player
SAVE_FILE = "save.json"
BACKUP_FILE = "save_backup.json"
SAVE_VERSION = 1

def create_new_player():
    print("\nNo save file found.")
    print("Creating new agent...\n")
    name = input("Enter your agent name: ").strip()
    if not name:
        name = "Agent"
    return Player(name)

def migrate_save(data):
    version = data.get("version",0)
    if version == 0:
        print("🔧 Updating old save file...")
        data["achievements"] = data.get("achievements",[])
        data["ciphers_unlocked"] = data.get("ciphers_unlocked",["Caesar"])
    data["version"] = SAVE_VERSION
    return data

def save(player):
    try:
        data = player.to_dict()
        data["version"] = SAVE_VERSION
        if os.path.exists(SAVE_FILE):
            shutil.copy(SAVE_FILE,BACKUP_FILE)
        temp_file = SAVE_FILE + ".tmp"
        with open(temp_file,"w") as file:
            json.dump(data,file,indent=4)
        os.replace(temp_file,SAVE_FILE)
        print("\n💾 Game Saved!")
    except Exception as error:
        print(f"\n❌ Error saving game: {error}")

def load():
    if not os.path.exists(SAVE_FILE):
        return create_new_player()
    try:
        with open(SAVE_FILE,"r") as file:
            data = json.load(file)
        data = migrate_save(data)
        print("\n✅ Save Loaded!\n")
        return Player.from_dict(data)
    except Exception as error:
        print("\n⚠️ Save file damaged!")
        print(error)
        if os.path.exists(BACKUP_FILE):
            print("\nAttempting backup recovery...")
            try:
                with open(BACKUP_FILE,"r") as file:
                    data = json.load(file)
                return Player.from_dict(data)
            except Exception:
                pass
        print("\nCreating fresh save...")
        return create_new_player()

def delete_save():
    deleted = False
    for file in [SAVE_FILE,BACKUP_FILE]:
        if os.path.exists(file):
            os.remove(file)
            deleted = True
    if deleted:
        print("\n🗑 Save Deleted!")
    else:
        print("\nNo save files exist.")

def autosave(player):
    try:
        data = player.to_dict()
        data["version"] = SAVE_VERSION
        with open(SAVE_FILE,"w") as file:
            json.dump(data,file,indent=4)
    except Exception:
        pass
        
if __name__ == "__main__":

    print("=" * 45)
    print("SAVE SYSTEM TEST")
    print("=" * 45)



    player = load()


    player.gain_xp(
        50
    )

    player.gain_coins(
        25
    )

    player.correct_answer()


    print(
        "\nPlayer after rewards:\n"
    )


    player.display_stats()


    save(
        player
    )


    print(
        "\nLoading save back...\n"
    )


    loaded = load()


    loaded.display_stats()