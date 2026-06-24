import sys, re

VOID     = '∅'
UNKNOWN  = '⊘'
TERMINAL = '∎'
STATE    = re.compile(r'⟨([^⟩]*)⟩')

def enter(state):
    s = state.strip()
    if s == VOID:    return
    if s == UNKNOWN: sys.stdout.write('⊘\n'); return
    sys.stdout.write(f'{s}\n')

def run(path):
    src = open(path, encoding='utf-8').read()
    for state in STATE.findall(src):
        enter(state)

run(sys.argv[1] if len(sys.argv) > 1 else 'origin.sse')
