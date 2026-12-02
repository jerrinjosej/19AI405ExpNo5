# ExpNo 5 : Implement Simple Hill Climbing Algorithm

### Name: Jerrin Jose J

### Register Number: 212225040152

## AIM:

To implement Simple Hill Climbing and generate the string Artificial Intelligence by changing one character at each accepted iteration.

## Theory

Simple Hill Climbing accepts the first neighbouring state that improves the current heuristic score. Here, a state is a printable ASCII string of the target length. The heuristic is the sum of absolute differences between corresponding character codes; score zero means an exact match. Single-character neighbours are examined in random order. Every accepted move strictly decreases the score, and an improving neighbour exists whenever any character differs from the target. A fixed random seed makes the experiment reproducible. Only accepted improvements are printed.

## DESIGN STEPS

### STEP 1:

Generate a random printable ASCII string of the target length using seed 42.

### STEP 2:

Evaluate the sum of absolute character-code differences.

### STEP 3:

Generate single-character mutations and examine them in shuffled order.

### STEP 4:

Accept the first mutation whose score is lower than the current score.

### STEP 5:

Repeat until the score becomes zero; display the final string and number of improvements.

## Program:

```python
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
```

## Output:

### Run 1

```text
$ python hill_climbing.py
```

Output:

```text
Target: Artificial Intelligence
Random seed: 42
Score: 1035  Solution: q.#~C?<1~-v~e+kV$#+;=`m
Score: 1031  Solution: q.#~C?<1~-vze+kV$#+;=`m
Score: 991  Solution: qV#~C?<1~-vze+kV$#+;=`m
Score: 987  Solution: qZ#~C?<1~-vze+kV$#+;=`m
Score: 917  Solution: qZ#~C?<1~-vze+kV$i+;=`m
Score: 875  Solution: GZ#~C?<1~-vze+kV$i+;=`m
Score: 859  Solution: GZ#~CO<1~-vze+kV$i+;=`m
Score: 853  Solution: GZ#~CU<1~-vze+kV$i+;=`m
Score: 775  Solution: GZw~CU<1~-vze+kV$i+;=`m
Score: 728  Solution: GZw~CU<1~-Gze+kV$i+;=`m
Score: 670  Solution: GZw~CU<1~-GzeekV$i+;=`m
Score: 660  Solution: GZw~CU<;~-GzeekV$i+;=`m
Score: 627  Solution: GZw~CU<;~NGzeekV$i+;=`m
Score: 609  Solution: GZw~wU<;~NGzeekV$i+;=`m
Score: 590  Solution: GZw~wU<;~NGzeekV$i+N=`m
Score: 553  Solution: GZw~wU<;~NGzeekV$i+Nb`m
Score: 541  Solution: GZw~wq<;~NGzeekV$i+Nb`m
Score: 526  Solution: Giw~wq<;~NGzeekV$i+Nb`m
Score: 525  Solution: Giw~wq<;~NGzeekV$i+Nc`m
Score: 515  Solution: Giw~wq<;~NGpeekV$i+Nc`m
Score: 496  Solution: Giwkwq<;~NGpeekV$i+Nc`m
Score: 477  Solution: GiwkwqO;~NGpeekV$i+Nc`m
Score: 440  Solution: GiwkwqO`~NGpeekV$i+Nc`m
Score: 388  Solution: GiwkwqO`~NGpeekV$ioNc`m
Score: 375  Solution: GiwkwqO`~[GpeekV$ioNc`m
Score: 370  Solution: GiwkwqO`~[GpeedV$ioNc`m
Score: 308  Solution: GiwkwqO`~[GpeedVvioNc`m
Score: 306  Solution: GywkwqO`~[GpeedVvioNc`m
Score: 302  Solution: CywkwqO`~[GpeedVvioNc`m
Score: 292  Solution: Cywkwqm`~[GpeedVvioNc`m
Score: 282  Solution: Cywkwqm`~[GpeedVvioXc`m
Score: 258  Solution: Cywkwqm`f[GpeedVvioXc`m
Score: 242  Solution: Cywkwqm`f[GpeedfvioXc`m
Score: 237  Solution: Cywkwqm`f[GpeedkvioXc`m
Score: 208  Solution: Cywkwqm`f[G?eedkvioXc`m
Score: 195  Solution: Cywkbqm`f[G?eedkvioXc`m
Score: 193  Solution: Cywkbqm`f[E?eedkvioXc`m
Score: 188  Solution: Cywkbqm`f[ENeedkvioXc`m
Score: 186  Solution: Cywkbqm`f[ENeedkvioXc`_
Score: 179  Solution: Cywkbq``f[ENeedkvioXc`_
Score: 178  Solution: Cywkbq``f\ENeedkvioXc`_
Score: 174  Solution: Cywkbq``f\ANeedkvioXc`_
Score: 163  Solution: Cywkbq``f\ANeedkviogc`_
Score: 155  Solution: Cywkbq``f\ANmedkviogc`_
Score: 151  Solution: Cywkbq``f\ANmedkviogg`_
Score: 138  Solution: Cywkbq``f\4Nmedkviogg`_
Score: 137  Solution: Cyrkbq``f\4Nmedkviogg`_
Score: 135  Solution: Cyrkdq``f\4Nmedkviogg`_
Score: 134  Solution: Cyrkdq``f\4Emedkviogg`_
Score: 125  Solution: Cyrkdq`if\4Emedkviogg`_
Score: 120  Solution: Cyrkdq`if\4Emjdkviogg`_
Score: 119  Solution: Cyrkdqeif\4Emjdkviogg`_
Score: 117  Solution: Cyrkdqeif\4Emjdkvioggb_
Score: 113  Solution: Cyrkdqeif\4Imjdkvioggb_
Score: 112  Solution: Cyrkdqeie\4Imjdkvioggb_
Score: 111  Solution: Cyrkdqdie\4Imjdkvioggb_
Score: 110  Solution: Cyrkdqdie]4Imjdkvioggb_
Score: 109  Solution: Cyrkdqdie]4Imjdkvioghb_
Score: 107  Solution: Cyrkdqdie]4Imjdkvimghb_
Score: 105  Solution: Cyrkdqdie]4Imjdkvikghb_
Score: 100  Solution: Cyrkdldie]4Imjdkvikghb_
Score:  97  Solution: Cyrkdldie`4Imjdkvikghb_
Score:  89  Solution: Cyrkdldie`4Imrdkvikghb_
Score:  87  Solution: Cyrkdldie`2Imrdkvikghb_
Score:  86  Solution: Clrkdldie`2Imrdkvikghb_
Score:  85  Solution: Clskdldie`2Imrdkvikghb_
Score:  82  Solution: Coskdldie`2Imrdkvikghb_
Score:  81  Solution: Coskdldie`2Imrekvikghb_
Score:  76  Solution: Coskdldiee2Imrekvikghb_
Score:  66  Solution: Coskdldiee2Imreklikghb_
Score:  64  Solution: Coskdldiee2Imreklikgjb_
Score:  62  Solution: Coskdldiee2Imreklikgjbi
Score:  59  Solution: Coskdldiee/Imreklikgjbi
Score:  58  Solution: Coskdldiee/Inreklikgjbi
Score:  55  Solution: Coskdldiee/Inreklikgobi
Score:  51  Solution: Coskdldiae/Inreklikgobi
Score:  50  Solution: Cosjdldiae/Inreklikgobi
Score:  49  Solution: Cosjdldiae/Inreklikgobh
Score:  47  Solution: Cqsjdldiae/Inreklikgobh
Score:  44  Solution: Cqsjdidiae/Inreklikgobh
Score:  41  Solution: Cqsjdidiae/Inreklihgobh
Score:  40  Solution: Cqsjdidiae/Inrellihgobh
Score:  39  Solution: Cqsjdidiae/Inrelliggobh
Score:  24  Solution: Cqsjdidiae Inrelliggobh
Score:  18  Solution: Cqsjdidiam Inrelliggobh
Score:  16  Solution: Cqsjdidiam Inrelliggobd
Score:  14  Solution: Cqsjdidiam Inrelligeobd
Score:  13  Solution: Cqsjdidiam Inrelligenbd
Score:  12  Solution: Cqsjdidiam Inuelligenbd
Score:  11  Solution: Cqsjgidiam Inuelligenbd
Score:  10  Solution: Cqsjgiciam Inuelligenbd
Score:   8  Solution: Aqsjgiciam Inuelligenbd
Score:   7  Solution: Aqsjgiciam Inuelligencd
Score:   6  Solution: Aqsigiciam Inuelligencd
Score:   5  Solution: Aqsificiam Inuelligencd
Score:   4  Solution: Aqsificial Inuelligencd
Score:   3  Solution: Arsificial Inuelligencd
Score:   2  Solution: Arsificial Intelligencd
Score:   1  Solution: Artificial Intelligencd
Score:   0  Solution: Artificial Intelligence
Accepted improvements: 99
Goal reached: True
```

## Result:

Thus, Simple Hill Climbing generated Artificial Intelligence with heuristic score zero by accepting single-character improvements.

## Reference

Lab template: https://github.com/swedha333/HILL-CLIMBING.git
