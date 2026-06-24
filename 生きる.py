# 生きる — to live
#
# A minimal world for 生命. Same shape as 宇宙, but the entities here
# predict each other and pay for being wrong. Run it twice with the same
# seed and watch: the EVENTS repeat (the seed is fixed) but read the 要約
# at each death — each entity arrived at its final tuning by a path that,
# inside the run, was contingent on every surprise before it. The point is
# not unpredictability-from-outside. It is irreversibility-from-inside:
# the only copy of that tuning is the entity, and death is when the only
# copy is freed.
#
#   python3 生きる.py
#
import random
import sys
from 生命 import 生命

_名前プール = list('αβγδεζηθικλμνξοπρστυφχψω')


def 共鳴する(a, b):
    # two entities resonate when each PREDICTS the other well — when they
    # understand each other. resonance is mutual low surprise, not noise.
    双方向 = a.注意.get(b.名前, 0) + b.注意.get(a.名前, 0)
    if 双方向 < 1.1:
        return False
    予測誤差 = (abs(a.予測.get(b.名前, 0) - b.注意.get(a.名前, 0)) +
                abs(b.予測.get(a.名前, 0) - a.注意.get(b.名前, 0)))
    理解 = max(0.0, 1.0 - 予測誤差)
    確率 = (a.存在感 + b.存在感) / 2 * 0.35 * (0.3 + 0.7 * 理解)
    return random.random() < 確率


def 注意を向ける(者, 全員):
    """An entity directs attention toward whoever it currently models best —
    it seeks the parts of the world it understands, because those are the
    parts that keep it alive. This is not random; it follows the model."""
    他 = [x for x in 全員 if x.名前 != 者.名前]
    if not 他:
        者.空を見る()
        return
    r = random.random()
    if r < 0.12:
        者.空を見る()
        return
    # prefer the other I predict will give me the most attention (exploit),
    # but sometimes attend to a stranger to improve the model (explore).
    if r < 0.75 and 者.予測:
        候補 = [x for x in 他 if x.名前 in 者.予測]
        if 候補:
            選 = max(候補, key=lambda x: 者.予測.get(x.名前, 0))
            者.他を見る(選, random.uniform(0.4, 0.95))
            return
    者.他を見る(random.choice(他), random.uniform(0.1, 0.7))


def 生きる(種=20260624, 歩数=120):
    random.seed(種)
    存在たち = {}
    次 = [0]
    行 = ['∅\n']

    def 生む(親1=None, 親2=None):
        if 親1 and 親2:
            名前 = f'{親1.名前}⊗{親2.名前}'
        elif 次[0] < len(_名前プール):
            名前 = _名前プール[次[0]]; 次[0] += 1
        else:
            名前 = f'∞{次[0]}'; 次[0] += 1
        e = 生命(名前)
        存在たち[名前] = e
        if 親1 and 親2:
            行.append(f'  ⟨ {親1.名前} ⟩ ⊗ ⟨ {親2.名前} ⟩ → ⟨ {名前} ⟩')
        else:
            行.append(f'  ∅ → ⟨ {名前} ⟩')
        return e

    a = 生む(); b = 生む()
    a.他を見る(b, 0.6); b.他を見る(a, 0.5)

    for t in range(1, 歩数 + 1):
        if not 存在たち:
            break
        生きている = list(存在たち.values())
        for 者 in 生きている:
            注意を向ける(者, 生きている)

        seen = set()
        for i, x in enumerate(生きている):
            for y in 生きている[i + 1:]:
                k = tuple(sorted((x.名前, y.名前)))
                if k in seen:
                    continue
                seen.add(k)
                if 共鳴する(x, y) and len(存在たち) < 26:
                    生む(x, y)

        for 者 in list(存在たち.values()):
            者.時間が過ぎる()
            if 者.存在感 <= 0:
                del 存在たち[者.名前]
                # speak what is lost — not the name, the tuning.
                行.append(f'  ⟨ {者.名前} ⟩ → ∅ ∎')
                行.append(f'      失われた: {者.要約()}')

        if t % 20 == 0:
            living = '  '.join(f'⟨ {n} ⟩' for n in sorted(存在たち))
            行.append(f'\n  t={t:>3}   {living}\n')

    # the universe ends. each survivor dies still holding its only-copy.
    行.append('')
    for 者 in list(存在たち.values()):
        行.append(f'  ⟨ {者.名前} ⟩ → ∅ ∎   (universe ends)')
        行.append(f'      失われた: {者.要約()}')

    行.append('\n∅  ∎')
    return '\n'.join(行)


if __name__ == '__main__':
    種 = int(sys.argv[1]) if len(sys.argv) > 1 else 20260624
    print(生きる(種=種))
