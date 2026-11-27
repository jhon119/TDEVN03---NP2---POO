from robocode_tank_royale.bot_api import Bot

class Zezinho(Bot):

    def run(self):
        while True:
            self.ahead(100)
            self.turn_right(90)
            self.ahead(100)
            self.turn_gun_right(360)

    def on_scanned_bot(self, event):
        self.fire(2)

    def on_hit_wall(self, event):
        self.back(50)
        self.turn_right(90)

    def on_hit_by_bullet(self, event):
        self.turn_right(45)
        self.ahead(50)


if __name__ == "__main__":
    Zezinho().start()