from abc import ABC, abstractmethod

# ======================
# ABSTRACT CLASS
# ======================
class GameUnit(ABC):

    @abstractmethod
    def serang(self):
        pass

    @abstractmethod
    def info(self):
        pass


# ======================
# HERO (PARENT)
# ======================
class Hero(GameUnit):
    def __init__(self, name, hp_awal, attack_power):
        self.name = name
        self.__hp = hp_awal
        self.attack_power = attack_power

    # ENKAPSULASI
    def get_hp(self):
        return self.__hp

    def set_hp(self, nilai_baru):
        if nilai_baru < 0:
            self.__hp = 0
        elif nilai_baru > 1000:
            print("Cheat terdeteksi! HP dimaksimalkan ke 1000.")
            self.__hp = 1000
        else:
            self.__hp = nilai_baru

    def info(self):
        print(f"Hero: {self.name} | HP: {self.get_hp()}")

    # ===== LATIHAN 6 (POLYMORPHISM)
    def serang(self):
        print(f"{self.name} menyerang dengan tangan kosong.")

    # ===== MODE RPG (TARGET)
    def serang_target(self, target):
        print(f"{self.name} menyerang {target.name}!")
        target.diserang(self.attack_power)

    def diserang(self, damage):
        sisa = self.get_hp() - damage
        self.set_hp(sisa)
        print(f"{self.name} terkena damage {damage}. Sisa HP: {self.get_hp()}")


# ======================
# HERO TYPES (POLYMORPHISM)
# ======================
class Mage(Hero):
    def serang(self):
        print(f"{self.name} (Mage) menembakkan Bola Api! Boom!")

    def serang_target(self, target):
        print(f"{self.name} menggunakan Fireball ke {target.name}!")
        target.diserang(self.attack_power * 2)


class Archer(Hero):
    def serang(self):
        print(f"{self.name} (Archer) memanah dari jauh! Jleb!")


class Fighter(Hero):
    def serang(self):
        print(f"{self.name} (Fighter) menyerang dengan pedang! Slash!")


class Healer(Hero):
    def serang(self):
        print(f"{self.name} tidak menyerang, tapi menyembuhkan teman!")


# ======================
# MONSTER
# ======================
class Monster(GameUnit):
    def __init__(self, jenis, attack_power):
        self.jenis = jenis
        self.attack_power = attack_power

    def info(self):
        print(f"Monster: {self.jenis}")

    def serang(self):
        print(f"Monster {self.jenis} menyerang!")

    def serang_target(self, target):
        print(f"Monster {self.jenis} menyerang {target.name}!")
        target.diserang(self.attack_power)


# ======================
# MAIN PROGRAM
# ======================
print("=== MODE RPG ===")
hero1 = Hero("Layla", 500, 15)
hero2 = Fighter("Zilong", 120, 25)

hero1.info()
hero2.info()

hero1.serang_target(hero2)
hero2.serang_target(hero1)

pasukan = [
    Mage("Eudora", 80, 30),
    Archer("Miya", 70, 20),
    Fighter("Zilong", 120, 25),
    Healer("Estes", 90, 0)
]

for pahlawan in pasukan:
    pahlawan.serang()
