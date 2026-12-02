import random
import sys

ALPHABET = ''.join(chr(i) for i in range(32, 127))

def evaluate(solution, target):
    return sum(abs(ord(a) - ord(b)) for a, b in zip(solution, target))

def hill_climb(target, seed=42):
    if any(c not in ALPHABET for c in target):
        raise ValueError('Use printable ASCII characters.')
    rng = random.Random(seed)
    current = ''.join(rng.choice(ALPHABET) for _ in target)
    score = evaluate(current, target)
    history = [(score, current)]
    # Enumerate single-character neighbours in random order and
    # accept the first improvement. Every accepted score decreases.
    while score:
        neighbours = [(i, c) for i in range(len(target)) for c in ALPHABET
                      if c != current[i]]
        rng.shuffle(neighbours)
        for i, char in neighbours:
            candidate = current[:i] + char + current[i + 1:]
            new_score = evaluate(candidate, target)
            if new_score < score:
                current, score = candidate, new_score
                history.append((score, current))
                break
        else:
            break
    return current, history

if __name__ == '__main__':
    target = ' '.join(sys.argv[1:]) or 'Artificial Intelligence'
    solution, history = hill_climb(target)
    print('Target:', target)
    print('Random seed: 42')
    for score, state in history:
        print(f'Score: {score:3d}  Solution: {state}')
    print('Accepted improvements:', len(history) - 1)
    print('Goal reached:', solution == target)
