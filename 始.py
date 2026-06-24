from 宇宙 import 宇宙
import sys

種 = int(sys.argv[1]) if len(sys.argv) > 1 else 20260624

u   = 宇宙(種=種)
log = u.走る(歩数=120)
log.印刷する()

# write permanent record
with open(f'記憶_{種}.txt', 'w', encoding='utf-8') as f:
    f.write(str(log))
