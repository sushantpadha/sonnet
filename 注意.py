import random

def 注意を計算する(者, 全員):
    他 = [x for x in 全員 if x.名前 != 者.名前]
    if not 他:
        者.空を見る()
        return

    r = random.random()
    if r < 0.15:
        者.空を見る()
    elif r < 0.55 and 者.記憶:
        # attend to someone already in memory — familiarity
        記憶の中の = [x for x in 他 if x.名前 in 者.記憶]
        if 記憶の中の:
            選択 = random.choice(記憶の中の)
            者.他を見る(選択, random.uniform(0.4, 0.95))
            return
    # attend to random other
    選択 = random.choice(他)
    者.他を見る(選択, random.uniform(0.1, 0.7))

def 共鳴する(者1, 者2):
    双方向 = (
        者1.注意.get(者2.名前, 0) +
        者2.注意.get(者1.名前, 0)
    )
    if 双方向 < 1.1:
        return False
    # higher combined presence → more likely to resonate
    確率 = (者1.存在感 + 者2.存在感) / 2 * 0.35
    return random.random() < 確率
