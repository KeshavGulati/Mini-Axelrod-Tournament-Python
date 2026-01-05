# Mini-Axelrod-Tournament
A humble replication of Axelrod's tournament involving different strategies for an iterated Prisoner's Dilemma
**(in progress)**

## Table of Contents
- [Introduction](#introduction)
  - [Prisoner's Dilemma](#prisoners-dilemma)
  - [Iterated Prisoner's Dilemma](#iterated-prisoners-dilemma)
  - [The Strategies](#the-strategies)
    - [Tit For Tat](#tit-for-tat)
    - [Grim Trigger](#grim-trigger)
    - [Always Defect](#always-defect)
    - [Always Co-operate](#always-cooperate)
    - [Random](#random-strategy)
- [Evaluation](#evaluation)
- [Results](#results)
  - [Tit For Tat](#tit-for-tat-1)
  - [Grim Trigger](#grim-trigger-1)
  - [Always Defect](#always-defect-1)
  - [Always Co-operate](#always-co-operate)
- [Comparison](#comparison)
- [Reflection](#reflection)


## Introduction
### Prisoner's Dilemma
This project broadly deals with a foundational problem in game theory referred to as *Prisoner's Dilemma.* <br>
Here is how it is often thought about. Two people, say person A and person B, have been detained for a minor crime, but the police suspect that they have also committed a major crime, which they indeed have. They are each taken into two separate rooms and given a choice- either choose to defect on their accomplice, in which case they can go free and their accomplice gets 5 years in prison, or not defect, in which case they both get 3 years in prison. <br>
Here is an illustration of the cost of defecting/not defecting: <br>
|              | B: Not Defect | B: Defect   |
|--------------|--------------|-------------|
| **A: Not Defect** | (3, 3)       | (0, 5)      |
| **A: Defect**    | (5, 0)       | (1, 1)      |
-----------------------------------------------------
The numbers in the paranthesis represent prison time for each. <br>
The way to evaluate this problem is by putting yourself in the shoes of either person and seeing what is the best option for you. Using the above table, we can see that if person B does not defect, it is best for person A *to* defect. Further, if person B does defect, it is still best for person A *to* defect. So, it is clear that regardless of what person B does it is most advantageous for person A to defect, and same applies to person B. Hence, the *dominant strategy* in a prisoner's dilemma is to defect.

### Iterated Prisoner's Dilemma
An iterated prisoner's dilemma is a prisoner's dilemma game run multiple times between two players. You can think of it as person A and person B getting repeatedly caught, and having to face the prisoner's dilemma, and after say 50 attempts, whoever has lesser jailtime wins. <br>
In 1980, Robert Axelrod published a [paper](https://www.jstor.org/stable/173638) in which he analyzed the results of a tournament that he had conducted to see which strategy comes out on top in an iterated prisoner's dilemma. The tournament was in a round robin format, and had 63 people submit their strategies as a computer algorithms., and the results saw the strategy *Tit For Tat* win on average. <br>
The payoff matrix I use for the iterated prisoner's dilemma is taken from Axelrod's original tournament. Here is what it looks like: <br>
|              | B: Cooperate | B: Defect   |
|--------------|--------------|-------------|
| **A: Cooperate** | (3, 3)   | (0, 5) |
| **A: Defect**    | (5, 0)   | (1, 1) |
-----------------------------------------------------
This payoff matrix is used to evaluating metric for the tournament.

### The Strategies

#### Tit For Tat

*Tit For Tat* is a very simple strategy, where we always co-operate on the first move, but then do whatever the other player did on their last move. Axelrod noted that what makes Tit for Tat stand out is its high standard in three components- niceness, forgiveness, and provocability, and that is why it does better than any other strategy in the tournament on average.

  ```python
  #' @param player_1_history All moves that player 1 has made so far
  #' @param player_2_history All moves that player 2 has made so far
  #' @param player Which player is using titfortat
  #' @return <list> player_1_history or player_2_history depending on which player uses titfortat
  def tit_for_tat(p1_hist, p2_hist, player):
    if player == "player1":
        p1_hist.append(1 if not p2_hist else p2_hist[-1])
        return p1_hist
    p2_hist.append(1 if not p1_hist else p1_hist[-1])
    return p2_hist
  ```

### Grim Trigger

*Grim Trigger* is a strategy based off-of Tit For Tat, but ranks very low in forgiveness. On the first move, we always co-operate, but if the other player ever defects, then we always defect in the subsequent moves.
    
  ```python
  #' @param player_1_history All moves that player 1 has made so far
  #' @param player_2_history All moves that player 2 has made so far
  #' @param player Which player is using grim trigger
  #' @return <list> player_1_history or player_2_history depending on which player uses titfortat
  def grim_trigger(p1_hist, p2_hist, player):
    if player == "player1":
        p1_hist.append(0 if 0 in p2_hist else 1)
        return p1_hist
    p2_hist.append(0 if 0 in p1_hist else 1)
    return p2_hist
  ```

### Always Defect

*Always Defect* is a very simple strategy, where we always defect regardless of what the other player chooses to do.

  ```python
  #' @param player_1_history All moves that player 1 has made so far
  #' @param player_2_history All moves that player 2 has made so far
  #' @param player Which player is using always defect
  #' @return <list> player_1_history or player_2_history depending on which player uses always defect
  def always_defect(p1_hist, p2_hist, player):
    if (player == "player1"):
      p1_hist.append(0)
      return p1_hist
    
    else:
      p2_hist.append(0)
      return p2_hist
  ```

### Always Cooperate

*Always Co-operate* is also a very simple strategy, where we always co-operate regardless of what the other player chooses to do.

  ```python
  #' @param player_1_history All moves that player 1 has made so far
  #' @param player_2_history All moves that player 2 has made so far
  #' @param player Which player is using always cooperate
  #' @return <list> player_1_history or player_2_history depending on which player uses always cooperate
  def always_cooperate(p1_hist, p2_hist, player):
    if (player == "player1"):
      p1_hist.append(1)
      return p1_hist

    else:
      p2_hist.append(1)
      return p2_hist

  ```

### Random Strategy

*Random Strategy* randomly chooses between defect and co-operate on every move, and aims to act as a control group experiment.

  ```python
  #' @param player_1_history All moves that player 1 has made so far
  #' @param player_2_history All moves that player 2 has made so far
  #' @param player Which player is using random strategy
  #' @return <list> player_1_history or player_2_history depending on which player uses random strategy
  def random_strategy(p1_hist, p2_hist, player):
    temp = np.random.choice([0, 1])
    if (player == "player1"):
      p1_hist.append(temp)
      return p1_hist

    else:
      p2_hist.append(temp)
      return p2_hist
  ```

## Evaluation

The evaluation is based on the payoff matrix shown before.

  ```python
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
  ```

## Results

### Tit For Tat

#### vs. Grim Trigger
![A graph showing two lines plots for titfortat score and
grim trigger score against
iterations](./plots/Tit%20for%20Tat%20vs%20Grim%20Trigger.png)

    
#### vs. Always Cooperate
![A graph showing two lines plots for titfortat score and
always co-operate score against
iterations](./plots/Tit%20for%20Tat%20vs%20Always%20Cooperate.png)

#### vs. Always Defect
![A graph showing two lines plots for titfortat score and
always defect score against
iterations](./plots/Tit%20for%20Tat%20vs%20Always%20Defect.png)

#### vs. Random
![A graph showing two lines plots for titfortat score and
random score against
iterations](./plots/Tit%20for%20Tat%20vs%20Random.png)

### Grim Trigger

#### vs. Always Cooperate
![A graph showing two lines plots for grim trigger score and
always co-operate score against
iterations](./plots/Grim%20Trigger%20vs%20Always%20Cooperate.png)

#### vs. Always Defect
![A graph showing two lines plots for grim trigger score and
always defect score against
iterations](./plots/Grim%20Trigger%20vs%20Always%20Defect.png)

#### vs. Random
![A graph showing two lines plots for grim trigger score and
random score against
iterations](./plots/Grim%20Trigger%20vs%20Random.png)

## Always Cooperate

#### vs. Always Defect
![A graph showing two lines plots for alays cooperate score
and always defect score against
iterations](./plots/Always%20Cooperate%20vs%20Always%20Defect.png)

#### vs. Random
![A graph showing two lines plots for alays cooperate score
and random score against
iterations](./plots/Always%20Cooperate%20vs%20Random.png)

### Always Defect

#### vs. Random
![A graph showing two lines plots for always defect score
and random score against
iterations](./plots/Always%20Defect%20vs%20Random.png)

## Comparison

![A lollipop chart showing each strategy’s total
point](./plots/comparison.png)

## Reflection
In the above comparison chart, we can see that the strategy that seems to do best is *Grim Trigger* and not *Tit For Tat,* which is probably because of the small sample of strategies I used, because of which the effect of not nice strategies such as Always Defect increases, and Tit For Tat does worse. With an increase in the sample of strategies, I suspect that I will be able to replicate the observations of Axelrod.


<br> <br> <br> <br> <br>
