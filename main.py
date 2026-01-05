
import os
import numpy as np
import matplotlib.pyplot as plt

def tit_for_tat(p1_hist, p2_hist, player):
    if player == "player1":
        p1_hist.append(1 if not p2_hist else p2_hist[-1])
        return p1_hist
    p2_hist.append(1 if not p1_hist else p1_hist[-1])
    return p2_hist

def grim_trigger(p1_hist, p2_hist, player):
    if player == "player1":
        p1_hist.append(0 if 0 in p2_hist else 1)
        return p1_hist
    p2_hist.append(0 if 0 in p1_hist else 1)
    return p2_hist

def always_cooperate(p1_hist, p2_hist, player):
    if (player == "player1"):
      p1_hist.append(1)
      return p1_hist

    else:
      p2_hist.append(1)
      return p2_hist

def always_defect(p1_hist, p2_hist, player):
    if (player == "player1"):
      p1_hist.append(0)
      return p1_hist
    
    else:
      p2_hist.append(0)
      return p2_hist

def random_strategy(p1_hist, p2_hist, player):
    temp = np.random.choice([0, 1])
    if (player == "player1"):
      p1_hist.append(temp)
      return p1_hist

    else:
      p2_hist.append(temp)
      return p2_hist

def evaluate(v1, v2):
    score1 = score2 = 0
    s1 = np.zeros(len(v1), dtype=int)
    s2 = np.zeros(len(v2), dtype=int)
    noise = 0.05
    v1 = np.where(np.random.rand(len(v1)) < noise, 1 - np.array(v1), v1)
    v2 = np.where(np.random.rand(len(v2)) < noise, 1 - np.array(v2), v2)

    for i in range(len(v1)):
        if v1[i] == 1 and v2[i] == 1:
            score1 += 3
            score2 += 3
        elif v1[i] == 0 and v2[i] == 0:
            score1 += 1
            score2 += 1
        elif v1[i] == 1:
            score2 += 5
        else:
            score1 += 5
        s1[i], s2[i] = score1, score2

    return dict(score1=score1, score2=score2, score_1_arr=s1, score_2_arr=s2)

def evaluate_and_plot(v1, v2, n1, n2):
    r = evaluate(v1, v2)
    x = np.arange(1, len(v1) + 1)
    plt.plot(x, r["score_1_arr"], marker="^", lw=3)
    plt.plot(x, r["score_2_arr"], marker="o", lw=3, alpha=0.3)
    plt.legend([n1, n2])
    return r

def play(f1, f2, n1, n2, s1, s2):
    res = []
    for i in range(1, 9):
        m1, m2 = [], []
        for _ in range(100):
            if i % 2:
                m1 = f1(m1, m2, "player1")
                m2 = f2(m1, m2, "player2")
            else:
                m2 = f2(m2, m1, "player1")
                m1 = f1(m2, m1, "player2")
        res.append((m1, m2))

    os.makedirs("plots", exist_ok=True)
    fig, ax = plt.subplots(2, 4, figsize=(12, 6))
    ax = ax.flatten()
    for i, a in enumerate(ax):
        plt.sca(a)
        t = evaluate_and_plot(res[i][0], res[i][1], n1, n2)

    plt.savefig(f"plots/{n1} vs {n2}.png")
    plt.close()
    return s1 + t["score1"], s2 + t["score2"]

if __name__ == "__main__":
    tft = gt = ac = ad = rs = 0
    
    #  Tit For Tat
    tft, gt = play(tit_for_tat, grim_trigger, "Tit for Tat", "Grim Trigger", tft, gt)
    tft, ac = play(tit_for_tat, always_cooperate, "Tit for Tat", "Always Cooperate", tft, ac)
    tft, ad = play(tit_for_tat, always_defect, "Tit for Tat", "Always Defect", tft, ad)
    tft, rs = play(tit_for_tat, random_strategy, "Tit for Tat", "Random", tft, rs)

    # Grim Trigger
    gt, ac = play(grim_trigger, always_cooperate, "Grim Trigger", "Always Cooperate", gt, ac)
    gt, ad = play(grim_trigger, always_defect, "Grim Trigger", "Always Defect", gt, ad)
    gt, rs = play(grim_trigger, random_strategy, "Grim Trigger", "Random", gt, rs)

    # Always Cooperate
    ac, ad = play(always_cooperate, always_defect, "Always Cooperate", "Always Defect", ac, ad)
    ac, rs = play(always_cooperate, random_strategy, "Always Cooperate", "Random", ac, rs)

    # Always Defect
    ad, rs = play(always_defect, random_strategy, "Always Defect", "Random", ad, rs)

    scores = np.array([
      tft,
      gt,
      ac,
      ad,
      rs
    ])

    mean_x = scores.mean()
    var_x = scores.var(ddof=1)  # ddof=1 to match R's var()

    tft = (tft - mean_x) / var_x
    gt  = ( gt - mean_x) / var_x
    ac  = ( ac - mean_x) / var_x
    ad  = ( ad - mean_x) / var_x
    rs  = ( rs - mean_x) / var_x

    labels = ['Tit For Tat', 'Grim Trigger', 'Always Cooperate', 'Always Defect', 'Random Strategy']
    
    fig, ax = plt.subplots()
    ax.stem([tft, gt, ac, ad, rs])
    ax.set_ylim(0)

    plt.title('Comparison')
    plt.xlabel('Strategies')
    plt.ylabel('Standardized Score')
    plt.xticks(range(len(labels)), labels)

    plt.savefig(f"plots/comparison.png")
    plt.close()