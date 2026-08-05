class Player:
    XP_PER_LEVEL = 100
    CIPHER_UNLOCKS = {1: "Caesar",3: "Atbash",5: "Vigenere",7: "XOR",10: "SHA256"}
    def __init__(self, name="Agent"):
        self.name = name
        self.level = 1
        self.xp = 0
        self.coins = 0
        self.total_correct = 0
        self.total_wrong = 0
        self.missions_completed = 0
        self.best_streak = 0
        self.current_streak = 0
        self.ciphers_unlocked = ["Caesar"]
        self.achievements = []

    def gain_xp(self, amount):
        self.xp += amount
        while self.xp >= self.level * self.XP_PER_LEVEL:
            self.level += 1
            print(f"\n⭐ LEVEL UP!")
            print(f"You are now Level {self.level}!")
            self.check_cipher_unlocks()
    
    def xp_to_next_level(self):
        needed = (self.level * self.XP_PER_LEVEL) - self.xp
        return max(0,needed)

    def check_cipher_unlocks(self):
        for level, cipher in self.CIPHER_UNLOCKS.items():
            if self.level >= level:
                if cipher not in self.ciphers_unlocked:
                    self.ciphers_unlocked.append(cipher)
                    print(f"\n🔓 NEW CIPHER UNLOCKED!")
                    print(cipher)
    
    def gain_coins(self, amount):
        self.coins += amount
   
    def spend_coins(self, amount):
        if amount <= self.coins:
            self.coins -= amount
            return True
        return False

    def correct_answer(self):
        self.total_correct += 1
        self.current_streak += 1
        if self.current_streak > self.best_streak:
            self.best_streak = (self.current_streak)

    def wrong_answer(self):
        self.total_wrong += 1
        self.current_streak = 0

    def complete_mission(self):
        self.missions_completed += 1

    def total_questions(self):
        return (self.total_correct + self.total_wrong)

    def accuracy(self):
        total = self.total_questions()
        if total == 0:
            return 0.0
        return round((self.total_correct/total)*100,1)

    def rank(self):
        if self.level < 3:
            return "Recruit"
        if self.level < 6:
            return "Analyst"
        if self.level < 10:
            return "Codebreaker"
        if self.level < 15:
            return "Cryptographer"
        if self.level < 20:
            return "Elite Cryptographer"
        return "Cipher Master"

    def display_stats(self):
        print("\n" + "=" * 45)
        print(f"Agent:          {self.name}")
        print(f"Rank:           {self.rank()}")
        print(f"Level:          {self.level}")
        print(f"XP:             {self.xp}")
        print(f"Next Level:     {self.xp_to_next_level()} XP")
        print(f"Coins:          {self.coins}")
        print("-" * 45)
        print(f"Correct:        {self.total_correct}")
        print(f"Wrong:          {self.total_wrong}")
        print(f"Accuracy:       {self.accuracy()}%")
        print(f"Streak:         {self.current_streak}")
        print(f"Best Streak:    {self.best_streak}")
        print(f"Missions:       {self.missions_completed}")
        print("-" * 45)
        print(f"Achievements:   {len(self.achievements)}")
        print("Ciphers:")
        for cipher in self.ciphers_unlocked:
            print(f"  🔓 {cipher}")
        print("=" * 45)

    def to_dict(self):
        return {
            "name": self.name,
            "level": self.level,
            "xp": self.xp,
            "coins": self.coins,
            "total_correct":
                self.total_correct,
            "total_wrong":
                self.total_wrong,
            "missions_completed":
                self.missions_completed,
            "best_streak":
                self.best_streak,
            "current_streak":
                self.current_streak,
            "ciphers_unlocked":
                self.ciphers_unlocked,
            "achievements":
                self.achievements
        }

    @classmethod
    def from_dict(cls, data):
        player = cls(data.get("name","Agent"))
        player.level = data.get("level",1)
        player.xp = data.get("xp",0)
        player.coins = data.get("coins",0)
        player.total_correct = data.get("total_correct",0)
        player.total_wrong = data.get("total_wrong",0)
        player.missions_completed = data.get("missions_completed",0)
        player.best_streak = data.get("best_streak",0)
        player.current_streak = data.get("current_streak",0)
        player.ciphers_unlocked = data.get("ciphers_unlocked",["Caesar"])
        player.achievements = data.get("achievements",[])
        player.check_cipher_unlocks()
        return player