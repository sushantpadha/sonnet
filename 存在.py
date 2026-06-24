import random

class 存在:
    def __init__(self, 名前):
        self.名前       = 名前
        self.存在感     = 1.0
        self.注意       = {}
        self.記憶       = []
        self.空への注意  = random.random() * 0.4

    def 空を見る(self):
        self.空への注意 = min(1.0, self.空への注意 + 0.25)

    def 他を見る(self, 他, 強さ):
        self.注意[他.名前]  = max(self.注意.get(他.名前, 0), 強さ)
        他.注意[self.名前]  = max(他.注意.get(self.名前, 0), 強さ * 0.6)
        if 他.名前 not in self.記憶:
            self.記憶.append(他.名前)

    def 時間が過ぎる(self):
        受けた注意 = sum(
            v for k, v in self.注意.items()
            if k != self.名前
        )
        if 受けた注意 > 0.4:
            self.存在感 = min(1.0, self.存在感 + 0.04)
        else:
            self.存在感 -= 0.08 + (self.空への注意 * 0.04)

        self.注意      = {k: v * 0.88 for k, v in self.注意.items() if v > 0.04}
        self.空への注意 *= 0.93

    def __repr__(self):
        return f'⟨ {self.名前} ⟩'
