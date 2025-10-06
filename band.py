class Band():
    def __init__(self, name: str, year_formed: int) -> None:
        self.name=name
        self.year_formed=year_formed
        self.is_active=True
        self.members=[]


    def split_up(self):
        self.is_active=False
    def reunite(self):
        self.is_active=True
    def add_member(self, name: str):
        self.members.append(name)
