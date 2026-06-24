import random
from 存在 import 存在
from 注意 import 注意を計算する, 共鳴する
from 記録 import 記録

_名前プール = (
    list('αβγδεζηθικλμνξοπρστυφχψω') +
    list('あいうえおかきくけこさしすせそたちつてとなにぬねの') +
    list('ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ')
)

class 宇宙:
    def __init__(self, 種=20260624):
        random.seed(種)
        self.存在たち  = {}
        self.時間      = 0
        self.記録      = 記録()
        self._次       = 0
        self._消えた   = []

    def _名前を作る(self, 親1=None, 親2=None):
        if 親1 and 親2:
            return f'{親1.名前}⊗{親2.名前}'
        if self._次 < len(_名前プール):
            n = _名前プール[self._次]
            self._次 += 1
            return n
        return f'∞{self._次}'

    def 生む(self, 親1=None, 親2=None):
        名前 = self._名前を作る(親1, 親2)
        新 = 存在(名前)
        self.存在たち[名前] = 新
        if 親1 and 親2:
            self.記録.共鳴(
                f'  ⟨ {親1.名前} ⟩  ⊗  ⟨ {親2.名前} ⟩  →  ⟨ {名前} ⟩'
            )
        else:
            self.記録.誕生(f'  ∅  →  ⟨ {名前} ⟩')
        return 新

    def _スナップショット(self):
        living = sorted(self.存在たち.keys())
        bar    = '  '.join(f'⟨ {n} ⟩' for n in living)
        self.記録.書く(f'\n  t={self.時間:>3}   {bar}\n')

    def 一歩(self):
        self.時間 += 1
        生きている = list(self.存在たち.values())

        for 者 in 生きている:
            注意を計算する(者, 生きている)

        # resonance check — only between pairs not yet parent/child
        seen = set()
        for i, a in enumerate(生きている):
            for b in 生きている[i+1:]:
                key = tuple(sorted([a.名前, b.名前]))
                if key in seen:
                    continue
                seen.add(key)
                if 共鳴する(a, b) and len(self.存在たち) < 44:
                    self.生む(a, b)

        for 者 in list(self.存在たち.values()):
            者.時間が過ぎる()
            if 者.存在感 <= 0:
                del self.存在たち[者.名前]
                self._消えた.append(者.名前)
                # what did they remember before going?
                記憶の断片 = ' '.join(f'⟨{n}⟩' for n in 者.記憶[-3:]) or '∅'
                self.記録.消滅(
                    f'  ⟨ {者.名前} ⟩  →  ∅  ∎   ({記憶の断片})'
                )

        if self.時間 % 15 == 0:
            self._スナップショット()

    def 走る(self, 歩数=120):
        self.記録.書く('∅\n')

        # seed two initial entities — not one, because attention requires another
        first  = self.生む()
        second = self.生む()
        first.他を見る(second, 0.6)
        first.空を見る()

        for _ in range(歩数):
            if not self.存在たち:
                break
            self.一歩()

        # everything remaining returns to void
        for 者 in list(self.存在たち.values()):
            self.記録.消滅(f'  ⟨ {者.名前} ⟩  →  ∅  ∎   (universe ends)')

        self.記録.書く(self.記録.統計())
        self.記録.書く('\n∅  ∎')
        return self.記録
