class Monster:
    def __init__(self, name, hp, dmg):
        self.name = name
        self.hp = hp
        self.dmg = dmg

    def show_info(self):
        print('------Статистика--------')
        print(f'Имя: {self.name}')
        print(f'❤️: {self.hp}')
        print(f'⚔️: {self.dmg}')

m1 = Monster("Дядя Витя",60, 20)
m1.show_info()
