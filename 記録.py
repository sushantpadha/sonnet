class 記録:
    def __init__(self):
        self.行 = []
        self.誕生数   = 0
        self.消滅数   = 0
        self.共鳴数   = 0

    def 書く(self, 行):
        self.行.append(行)

    def 誕生(self, 行):
        self.行.append(行)
        self.誕生数 += 1

    def 消滅(self, 行):
        self.行.append(行)
        self.消滅数 += 1

    def 共鳴(self, 行):
        self.行.append(行)
        self.共鳴数 += 1

    def 統計(self):
        return (
            f'\n  ⟨ 誕生:{self.誕生数} | 共鳴:{self.共鳴数} | 消滅:{self.消滅数} ⟩'
        )

    def __str__(self):
        return '\n'.join(self.行)

    def 印刷する(self):
        print(str(self))
