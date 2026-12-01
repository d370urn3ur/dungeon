from model.player import Player
from typing import Optional

class Item:
    def __init__(self, name: str):
        self.name = name

class Consumable(Item):
    def __init__(self, name: str):
        super().__init__(name)
        self.name = name
    def trigger(self, player: Player):
        """
        Base method for all consumables
        """
        pass

class HealingPotion(Consumable):
    def __init__(self, name: str, text: str):
        super().__init__(name)
        self.text = text
    def trigger(self, player: Player):
        # TODO: heal player
        pass

class Interaction:

    def __init__(self, name: str):
        self.name = name

    def trigger(self, player: Player) -> dict:
        """
        Base method for all interactions
        """
        return { 'title': self.name, 'message': 'Nothing happened.' }

class Sign(Interaction):

    def __init__(self, name: str, text: str):
        super().__init__(name)
        self.text = text

    def trigger(self, player: Player) -> dict:
        return {
            'title': self.name,
            'message': self.text
        }

class Chest(Interaction):

    def __init__(self, name: str, text: str, item: Item):
        super().__init__(name)
        self.text = text
        self.item = item
        self.is_open = False

    def trigger(self, player: Player) -> dict:
        if self.is_open:
            return { 'title': self.name, 'message': 'The chest is empty' }

        self.is_open = True
        # TODO: add item to inventory

        return { 
            'title': self.name, 
            'message': f'You got a {self.item.name}!' 
        }