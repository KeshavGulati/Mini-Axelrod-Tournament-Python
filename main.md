# Iterated Prisoner's Dilemma (Python Version)

## Python Implementation (from `main.py`)

```python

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

def always_cooperate(hist, *_):
    hist.append(1)
    return hist

def always_defect(hist, *_):
    hist.append(0)
    return hist

def random_strategy(hist, *_):
    hist.append(np.random.choice([0, 1]))
    return hist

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
    tft, gt = play(tit_for_tat, grim_trigger, "Tit for Tat", "Grim Trigger", tft, gt)
    ac, rs = play(always_cooperate, random_strategy, "Always Cooperate", "Random", ac, rs)
    ad, rs = play(always_defect, random_strategy, "Always Defect", "Random", ad, rs)

```

## Original Analysis & Results

## Simulating a Tournament for Different Strategies in an Iterated Prisoner’s Dilemma

### Tit For Tat

    #' @param player_1_history All moves that player 1 has made so far
    #' @param player_2_history All moves that player 2 has made so far
    #' @param player Which player is using titfortat
    #' @return <list> player_1_history or player_2_history depending on which player uses titfortat
    tit_for_tat <- function(player_1_history, player_2_history, player) {
      if (player == "player1") {
        # If this is the first move, then we co-operate
        if (length(player_2_history) == 0) {
          player_1_history <- append(player_1_history, 1)

        } else {
          # otherwise, copy the other player's last move
          player_1_history <- append(player_1_history, player_2_history[length(player_2_history)])

        }

        player_1_history

      } else {
        # If this is the first move, then we co-operate
        if (length(player_2_history) == 0) {
          player_2_history <- append(player_2_history, 1)

        } else {
          # otherwise, copy the oher player's last move
          player_2_history <- append(player_2_history, player_1_history[length(player_1_history)])

        }

        player_2_history

      }

    }

### Grim Trigger

    #' @param player_1_history All moves that player 1 has made so far
    #' @param player_2_history All moves that player 2 has made so far
    #' @param player Which player is using grim trigger
    #' @return <list> player_1_history or player_2_history depending on which player uses titfortat
    grim_trigger <- function(player_1_history, player_2_history, player) {
      if (player == "player1") {
        # If this is the first move, then we co-operate
        if (length(player_1_history) == 0) {
          player_1_history <- append(player_1_history, 1)

        } else {
          # Otherwise, we defect if the oter player has defected even once
          if (0 %in% player_2_history) {
          player_1_history <- append(player_1_history, 0)  # Player 1 defects if Player 2 has defected
          
          } else {
            player_1_history <- append(player_1_history, 1)  # Player 1 cooperates if Player 2 has not defected

          }

        }

        return(player_1_history)

      } else {
        # If this is the first move, then we co-operate
        if (length(player_2_history) == 0) {
          player_2_history <- append(player_2_history, 1)

        } else {
          # Otherwise, we defect if the other player has defected even once
          if (0 %in% player_1_history) {
            player_2_history <- append(player_2_history, 0)  # Player 2 defects if Player 1 has defected
          
          } else {
            player_2_history <- append(player_2_history, 1)  # Player 2 cooperates if Player 1 has not defected

          }

        }

        return(player_2_history)

      }

    }

### Always Defect

    #' @param player_1_history All moves that player 1 has made so far
    #' @param player_2_history All moves that player 2 has made so far
    #' @param player Which player is using always defect
    #' @return <list> player_1_history or player_2_history depending on which player uses always defect
    always_defect <- function(player_1_history, player_2_history, player) {
      if (player == "player1") {
        player_1_history <- append(player_1_history, 0)  # Player 1 always defects
        return(player_1_history)

      } else {
        player_2_history <- append(player_2_history, 0)  # Player 2 always defects
        return(player_2_history)

      }

    }

### Always Cooperate

    #' @param player_1_history All moves that player 1 has made so far
    #' @param player_2_history All moves that player 2 has made so far
    #' @param player Which player is using always cooperate
    #' @return <list> player_1_history or player_2_history depending on which player uses always cooperate
    always_cooperate <- function(player_1_history, player_2_history, player) {
      if (player == "player1") {
        player_1_history <- append(player_1_history, 1)  # Player 1 always cooperates
        return(player_1_history)

      } else {
        player_2_history <- append(player_2_history, 1)  # Player 2 always cooperates
        return(player_2_history)

      }

    }

### Random Strategy

    #' @param player_1_history All moves that player 1 has made so far
    #' @param player_2_history All moves that player 2 has made so far
    #' @param player Which player is using random strategy
    #' @return <list> player_1_history or player_2_history depending on which player uses random strategy
    random_strategy <- function(player_1_history, player_2_history, player) {
      if (player == "player1") {
        player_1_history <- append(player_1_history, sample(0:1, 1))  # Player 1 randomly chooses to cooperate or defect
        return(player_1_history)

      } else {
        player_2_history <- append(player_2_history, sample(0:1, 1))  # Player 2 randomly chooses to cooperate or defect
        return(player_2_history)

      }

    }

### Evaluation

    evaluate <- function(v1, v2) {
      # Initialize scores
      score1 <- score2 <- 0
      score_1_arr <- numeric(length(v1))
      score_2_arr <- numeric(length(v2))
      
      # Initialize scores array
      score_1_arr[1] <- score1
      score_2_arr[1] <- score2

      # Noise probability
      noise_prob <- 0.05

      # Apply noise to v1 and v2
      v1 <- ifelse(runif(length(v1)) < noise_prob, 1 - v1, v1)
      v2 <- ifelse(runif(length(v2)) < noise_prob, 1 - v2, v2)
      
      # Iterate through the moves
      for (i in seq_along(v1)) {
        if (v1[i] == 1 && v2[i] == 1) {
          score1 <- score1 + 3
          score2 <- score2 + 3
        } else if (v1[i] == 0 && v2[i] == 0) {
          score1 <- score1 + 1
          score2 <- score2 + 1
        } else if (v1[i] == 1 && v2[i] == 0) {
          score2 <- score2 + 5
        } else {
          score1 <- score1 + 5
        }

        # Update scores array
        score_1_arr[i] <- score1
        score_2_arr[i] <- score2

      }

      print("inside evaluate")
      cat("score_1_arr = ", score_1_arr, "\n")
      cat("score_2_arr = ", score_2_arr, "\n")
      
      return(list(score1 = score1, 
                  score2 = score2, 
                  score_1_arr = score_1_arr, 
                  score_2_arr = score_2_arr
                )
              )

    }

    evaluate_and_plot <- function(player_1_moves, player_2_moves, player1, player2) {
      # cat("inide evaluate_and_plot, player_1_moves = ", player_1_moves, "\n")
      # cat("inide evaluate_and_plot, player_2_moves = ", player_2_moves, "\n")
      temp <- evaluate(player_1_moves, player_2_moves)
      player_1_score <- temp$score1
      player_2_score <- temp$score2
      player_1_score_arr <- temp$score_1_arr
      player_2_score_arr <- temp$score_2_arr

      xValue <- 1:100
      yValue <- c(1, max(player_1_score, player_2_score))

      plot(player_1_score_arr ~ xValue, type="b", 
        col=rgb(0, 0, 1, 1), bty="l", xlab="Iterations", ylab="Score", lwd=3, pch=17, ylim=yValue
      )

      lines(player_2_score_arr ~ xValue, col=rgb(1, 0, 0, 0.3), lwd=3, pch=19, type="b")

      legend("bottomleft",
            legend = c(player1, player2),
            pch = c(17, 19),
            col=c("blue", "red"))

      text(x = 50, y = max(player_1_score_arr, player_2_score_arr) - 2,
           labels = paste(player1, " Score:", player_1_score), col = "black", cex = 1.5)
      
      text(x = 50, y = max(player_1_score_arr, player_2_score_arr) - 40,
           labels = paste(player2, " Score:", player_2_score), col = "black", cex = 1.5)

      return(list(strat_1_score = player_1_score, 
                  strat_2_score = player_2_score, 
                  strat_1_score_arr = player_1_score_arr, 
                  strat_2_score_arr = player_2_score_arr
                )
              )

      
    }

### The Tournament

    library(ggplot2)
    tft_final_score <- 0
    gt_final_score <- 0
    ac_final_score <- 0
    ad_final_score <- 0
    rs_final_score <- 0

### Tit for Tat

    play <- function(strat1_func, strat2_func, strat1_name, strat2_name, strat1_final_score, strat2_final_score) {
      results <- list()

      # Eight rounds
      for (i in 1:8) {
        strat1_moves <- strat2_moves <- c()

        # First round strat1 goes first, then alternate
        if (i %% 2 != 0) {
          # 100 iterations
          for (j in 1:100) {
            # Player 1 = strat1, Player 2 = strat2
            strat1_moves <- strat1_func(strat1_moves, strat2_moves, "player1")
            strat2_moves <- strat2_func(strat1_moves, strat2_moves, "player2")

          }

        } else {
          # 100 iterations
          for (j in 1:100) {
            # Player 1 = strat2, Player 2 = strat1
            strat2_moves <- strat2_func(strat2_moves, strat1_moves, "player1")
            strat1_moves <- strat1_func(strat2_moves, strat1_moves, "player2")

          }

        }

        # cat("inside round, gt_moves = ", gt_moves)
        results[[i]] <- list(strat1_moves = strat1_moves, strat2_moves = strat2_moves)

      }

      # cat("results[[1]]$gt_moves = ", results[[1]]$gt_moves)

      plot_path <- paste("./plots/", strat1_name, " vs ", strat2_name, ".png", sep="")
      png(plot_path, width = 1200, height = 600)
      par(mfrow = c(2, 4))

      for (i in 1:8) {
        temp <- evaluate_and_plot(
                  results[[i]]$strat1_moves, 
                  results[[i]]$strat2_moves,
                  strat1_name,
                  strat2_name 
                )

      }

      par(mfrow = c(1, 1))
      dev.off()  # Close device and write file

      strat1_final_score <- strat1_final_score + temp$strat_1_score
      strat2_final_score <- strat2_final_score + temp$strat_2_score
      return(c(strat1_final_score, strat2_final_score))

    }

    temp <- play(tit_for_tat, grim_trigger, "Tit for Tat", "Grim Trigger", tft_final_score, gt_final_score)

    ## [1] "inside evaluate"
    ## score_1_arr =  0 3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 54 57 60 63 66 69 72 77 80 83 86 89 92 95 98 101 104 104 107 110 110 113 116 119 122 125 128 131 134 137 140 143 146 149 152 155 160 163 166 169 174 179 182 185 188 191 191 194 197 200 203 206 209 212 215 218 221 224 227 230 233 236 239 244 247 250 253 256 259 262 265 268 271 274 274 277 280 280 283 286 287 290 
    ## score_2_arr =  5 8 11 14 17 20 23 26 29 32 35 38 41 44 47 50 53 56 59 62 65 68 71 74 77 77 80 83 86 89 92 95 98 101 104 109 112 115 120 123 126 129 132 135 138 141 144 147 150 153 156 159 162 165 165 168 171 174 174 174 177 180 183 186 191 194 197 200 203 206 209 212 215 218 221 224 227 230 233 236 239 239 242 245 248 251 254 257 260 263 266 269 274 277 280 285 288 291 292 295

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 6 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 56 59 62 65 68 73 78 81 84 87 90 90 93 93 96 99 102 105 108 108 111 114 117 120 123 126 129 132 135 138 141 144 147 150 153 156 159 162 165 168 171 174 177 180 183 186 189 192 195 200 203 206 209 214 217 220 223 226 229 232 235 238 241 244 247 250 253 256 259 262 265 268 271 274 277 280 283 286 289 292 295 298 
    ## score_2_arr =  3 6 11 14 17 20 23 26 29 32 35 38 41 44 47 50 53 56 56 59 62 65 68 68 68 71 74 77 80 85 88 93 96 99 102 105 108 113 116 119 122 125 128 131 134 137 140 143 146 149 152 155 158 161 164 167 170 173 176 179 182 185 188 191 194 197 200 200 203 206 209 209 212 215 218 221 224 227 230 233 236 239 242 245 248 251 254 257 260 263 266 269 272 275 278 281 284 287 290 293

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 54 57 60 63 66 69 72 75 78 81 84 87 90 93 93 96 99 104 107 112 115 118 121 124 127 130 133 136 139 142 145 150 153 156 159 162 165 168 168 171 174 177 180 183 186 189 192 195 198 201 204 207 210 213 218 221 224 227 230 233 236 239 242 245 248 251 254 257 258 258 261 264 267 270 273 276 279 282 285 290 293 296 299 
    ## score_2_arr =  3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 54 57 60 63 66 69 72 75 78 81 84 87 90 93 98 101 104 104 107 107 110 113 116 119 122 125 128 131 134 137 140 140 143 146 149 152 155 158 163 166 169 172 175 178 181 184 187 190 193 196 199 202 205 208 208 211 214 217 220 223 226 229 232 235 238 241 244 247 248 253 256 259 262 265 268 271 274 277 280 280 283 286 289

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 54 57 60 63 66 69 72 75 78 81 84 87 90 93 93 96 99 102 105 108 111 114 114 117 120 123 123 126 129 129 132 135 138 141 144 147 150 153 156 159 162 165 168 171 174 177 180 180 183 186 189 192 195 198 201 204 207 210 213 216 219 222 225 228 231 234 237 240 243 246 249 252 255 258 261 264 267 270 273 276 279 282 285 
    ## score_2_arr =  3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 54 57 60 63 66 69 72 75 78 81 84 87 90 93 98 101 104 107 110 113 116 119 124 127 130 133 138 141 144 149 152 155 158 161 164 167 170 173 176 179 182 185 188 191 194 197 200 205 208 211 214 217 220 223 226 229 232 235 238 241 244 247 250 253 256 259 262 265 268 271 274 277 280 283 286 289 292 295 298 301 304 307 310

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 9 12 15 18 21 24 24 24 27 30 33 33 36 39 42 45 48 51 51 56 59 62 65 68 71 76 76 79 82 85 88 91 94 97 100 103 106 109 112 115 118 121 121 124 127 130 133 136 139 142 145 148 151 154 157 160 163 166 166 169 172 175 178 183 186 189 192 195 198 201 204 207 207 210 210 213 216 219 222 225 228 231 234 237 240 240 243 246 249 252 257 260 260 263 266 269 272 
    ## score_2_arr =  3 6 9 14 17 20 23 26 29 34 39 42 45 48 53 56 59 62 65 68 71 76 76 79 82 85 88 91 91 96 99 102 105 108 111 114 117 120 123 126 129 132 135 138 141 146 149 152 155 158 161 164 167 170 173 176 179 182 185 188 191 196 199 202 205 208 208 211 214 217 220 223 226 229 232 237 240 245 248 251 254 257 260 263 266 269 272 275 280 283 286 289 292 292 295 300 303 306 309 312

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 15 20 23 28 28 31 34 37 40 43 43 43 46 49 52 55 58 59 62 65 68 71 74 77 80 83 86 86 89 92 95 98 101 106 109 112 117 120 123 126 129 129 132 135 140 143 143 146 149 154 157 160 160 165 168 171 174 177 182 185 188 191 194 197 200 203 206 209 212 215 218 221 221 224 227 230 233 236 239 239 242 245 248 251 254 257 260 263 266 266 269 272 275 278 281 284 
    ## score_2_arr =  3 6 9 12 15 15 18 18 23 26 29 32 35 38 43 48 51 54 57 60 63 64 67 70 73 76 79 82 85 88 91 96 99 102 105 108 111 111 114 117 117 120 123 126 129 134 137 140 140 143 148 151 154 154 157 160 165 165 168 171 174 177 177 180 183 186 189 192 195 198 201 204 207 210 213 216 221 224 227 230 233 236 239 244 247 250 253 256 259 262 265 268 271 276 279 282 285 288 291 294

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 15 18 21 24 27 30 33 33 36 39 42 45 48 51 54 59 59 59 62 65 68 71 74 77 80 83 86 89 92 95 98 101 104 107 110 113 113 118 121 124 127 130 133 136 141 144 147 150 153 156 159 162 165 168 171 174 177 177 182 185 188 191 194 197 200 203 206 209 214 217 220 223 226 229 232 235 235 238 241 244 247 250 253 256 259 262 265 268 271 274 277 277 280 283 286 289 
    ## score_2_arr =  3 6 9 12 15 18 21 24 27 30 33 38 41 44 47 50 53 56 59 59 64 69 72 75 78 81 84 87 90 93 96 99 102 105 108 111 114 117 120 123 128 128 131 134 137 140 143 146 146 149 152 155 158 161 164 167 170 173 176 179 182 187 187 190 193 196 199 202 205 208 211 214 214 217 220 223 226 229 232 235 240 243 246 249 252 255 258 261 264 267 270 273 276 279 282 287 290 293 296 299

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 15 18 21 24 27 30 33 33 33 36 41 44 47 50 55 58 61 64 67 70 73 76 79 82 85 88 91 94 97 100 103 106 109 112 115 118 121 124 127 130 133 136 139 142 145 148 151 154 157 160 163 166 169 172 172 175 178 181 184 187 190 193 196 201 204 205 208 211 214 217 220 223 226 229 232 235 238 241 244 247 250 253 258 263 266 269 272 275 278 283 286 286 291 294 297 300 
    ## score_2_arr =  3 6 9 12 15 18 21 24 27 30 33 38 43 46 46 49 52 55 55 58 61 64 67 70 73 76 79 82 85 88 91 94 97 100 103 106 109 112 115 118 121 124 127 130 133 136 139 142 145 148 151 154 157 160 163 166 169 172 177 180 183 186 189 192 195 198 201 201 204 205 208 211 214 217 220 223 226 229 232 235 238 241 244 247 250 253 253 253 256 259 262 265 268 268 271 276 276 279 282 285

    tft_final_score <- temp[1]
    gt_final_score <- temp[2]

**Results** ![A graph showing two lines plots for titfortat score and
grim trigger score against
iterations](./plots/Tit%20for%20Tat%20vs%20Grim%20Trigger.png)

    temp <- play(tit_for_tat, always_cooperate, "Tit for Tat", "Always Co-operate", tft_final_score, ac_final_score)

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 15 18 21 24 27 30 33 36 39 42 42 45 48 51 51 54 57 60 63 66 69 72 75 78 81 86 89 92 95 98 101 104 107 110 113 116 119 122 125 130 133 136 139 142 145 148 151 154 157 160 163 166 169 172 175 178 181 184 187 190 195 198 201 204 204 209 212 215 218 221 224 227 230 233 236 239 242 245 248 251 254 257 260 260 263 266 269 272 275 278 283 283 286 289 292 295 
    ## score_2_arr =  3 6 9 12 15 18 21 24 27 30 33 36 39 42 47 50 53 56 61 64 67 70 73 76 79 82 85 88 91 91 94 97 100 103 106 109 112 115 118 121 124 127 130 130 133 136 139 142 145 148 151 154 157 160 163 166 169 172 175 178 181 184 187 190 190 193 196 199 204 204 207 210 213 216 219 222 225 228 231 234 237 240 243 246 249 252 255 260 263 266 269 272 275 278 278 283 286 289 292 295

    ## [1] "inside evaluate"
    ## score_1_arr =  3 3 6 9 12 15 18 21 24 27 30 33 36 39 39 44 47 47 50 53 56 59 62 65 68 71 74 77 80 83 86 89 92 95 98 101 104 107 107 110 113 116 119 122 125 130 135 138 141 144 147 150 153 156 159 162 165 168 168 171 174 177 180 183 186 189 192 195 195 198 201 204 207 210 213 213 216 219 222 225 228 231 234 237 240 243 246 249 252 255 258 261 264 267 270 273 276 279 282 287 
    ## score_2_arr =  3 8 11 14 17 20 23 26 29 32 35 38 41 44 49 49 52 57 60 63 66 69 72 75 78 81 84 87 90 93 96 99 102 105 108 111 114 117 122 125 128 131 134 137 140 140 140 143 146 149 152 155 158 161 164 167 170 173 178 181 184 187 190 193 196 199 202 205 210 213 216 219 222 225 228 233 236 239 242 245 248 251 254 257 260 263 266 269 272 275 278 281 284 287 290 293 296 299 302 302

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 54 57 60 65 68 71 71 74 77 80 83 86 89 92 95 98 101 104 107 110 115 118 121 126 129 132 135 138 141 144 147 150 153 156 159 162 165 168 171 174 177 180 183 186 189 192 195 195 195 198 201 204 207 210 213 216 219 222 225 228 231 234 237 240 243 246 249 252 255 258 261 264 267 270 273 273 276 279 282 285 288 291 
    ## score_2_arr =  3 6 9 14 17 20 23 26 29 32 35 38 41 44 47 50 53 56 59 62 65 65 68 71 76 79 82 85 88 91 94 97 100 103 106 109 112 115 115 118 121 121 124 127 130 133 136 139 142 145 148 151 154 157 160 163 166 169 172 175 178 181 184 187 190 195 200 203 206 209 212 215 218 221 224 227 230 233 236 239 242 245 248 251 254 257 260 263 266 269 272 275 278 283 286 289 292 295 298 301

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 54 57 60 60 60 63 66 69 69 69 72 75 80 83 86 89 92 95 98 101 104 107 110 113 116 119 122 125 128 131 134 137 140 143 146 149 152 155 158 161 164 167 170 173 176 179 182 185 188 191 194 199 202 205 208 211 214 217 220 223 226 229 232 235 238 241 244 247 250 253 256 259 262 265 268 271 274 279 282 285 288 291 294 
    ## score_2_arr =  3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 54 57 60 65 70 73 76 79 84 89 92 95 95 98 101 104 107 110 113 116 119 122 125 128 131 134 137 140 143 146 149 152 155 158 161 164 167 170 173 176 179 182 185 188 191 194 197 200 203 206 209 209 212 215 218 221 224 227 230 233 236 239 242 245 248 251 254 257 260 263 266 269 272 275 278 281 284 284 287 290 293 296 299

    ## [1] "inside evaluate"
    ## score_1_arr =  0 0 3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 45 48 51 54 57 60 63 66 69 74 77 80 83 86 89 92 95 98 101 104 107 110 113 116 119 122 125 128 131 136 141 146 149 152 155 158 161 164 167 170 173 176 179 182 185 188 191 194 199 199 202 205 208 211 214 217 220 223 226 229 232 235 238 241 244 247 247 250 255 258 261 264 267 270 273 276 279 282 285 288 291 294 297 
    ## score_2_arr =  5 10 13 16 19 22 25 28 31 34 37 40 43 46 49 52 55 60 63 66 69 72 75 78 81 84 84 87 90 93 96 99 102 105 108 111 114 117 120 123 126 129 132 135 138 141 141 141 141 144 147 150 153 156 159 162 165 168 171 174 177 180 183 186 189 189 194 197 200 203 206 209 212 215 218 221 224 227 230 233 236 239 242 247 250 250 253 256 259 262 265 268 271 274 277 280 283 286 289 292

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 9 12 15 18 21 24 27 27 30 33 36 39 42 45 48 51 54 57 60 60 63 66 69 72 75 78 81 84 87 90 93 96 99 102 105 108 111 116 119 119 122 125 128 131 134 137 140 143 146 149 152 152 155 158 161 164 167 170 173 176 179 182 185 188 191 194 197 200 203 206 209 212 215 218 221 224 227 230 233 236 239 242 245 248 251 254 257 260 263 268 271 274 277 280 283 286 289 
    ## score_2_arr =  3 6 9 14 17 20 23 26 29 32 37 40 43 46 49 52 55 58 61 64 67 70 75 78 81 84 87 90 93 96 99 102 105 108 111 114 117 120 123 126 126 129 134 137 140 143 146 149 152 155 158 161 164 167 172 175 178 181 184 187 190 193 196 199 202 205 208 211 214 217 220 223 226 229 232 235 238 241 244 247 250 253 256 259 262 265 268 271 274 277 280 283 283 286 289 292 295 298 301 304

    ## [1] "inside evaluate"
    ## score_1_arr =  3 8 11 14 17 20 23 26 29 32 35 38 41 44 47 50 50 53 56 59 62 65 68 71 74 77 80 83 86 89 92 97 100 103 106 109 109 112 115 118 121 124 129 132 135 138 141 144 147 152 155 158 161 164 164 167 172 175 178 181 184 187 190 193 196 199 199 202 207 207 210 213 216 219 222 222 225 228 233 236 239 242 245 248 251 254 257 260 263 266 269 272 275 278 281 284 287 290 293 296 
    ## score_2_arr =  3 3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 50 53 56 59 62 65 68 71 74 77 80 83 86 89 92 92 95 98 101 104 109 112 115 118 121 124 124 127 130 133 136 139 142 142 145 148 151 154 159 162 162 165 168 171 174 177 180 183 186 189 194 197 197 202 205 208 211 214 217 222 225 228 228 231 234 237 240 243 246 249 252 255 258 261 264 267 270 273 276 279 282 285 288 291

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 51 54 54 57 60 63 66 69 72 75 78 81 84 87 90 93 96 99 102 105 108 111 114 117 120 123 126 129 129 132 137 140 143 143 146 149 152 155 158 161 164 167 170 173 176 179 182 185 188 191 194 197 200 203 206 209 209 212 212 215 218 223 226 229 232 235 238 241 244 247 250 253 256 259 264 267 270 273 278 281 284 287 290 
    ## score_2_arr =  3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 56 59 64 67 70 73 76 79 82 85 88 91 94 97 100 103 106 109 112 115 118 121 124 127 130 133 136 139 144 147 147 150 153 158 161 164 167 170 173 176 179 182 185 188 191 194 197 200 203 206 209 212 215 218 221 224 229 232 237 240 243 243 246 249 252 255 258 261 264 267 270 273 276 279 279 282 285 288 288 291 294 297 300

    tft_final_score <- temp[1]
    ac_final_score <- temp[2]

**Results** ![A graph showing two lines plots for titfortat score and
grim trigger score against
iterations](./plots/Tit%20for%20Tat%20vs%20Always%20Co-operate.png)

    temp <- play(tit_for_tat, always_defect, "Tit for Tat", "Always Defect", tft_final_score, ad_final_score)

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 2 3 4 5 6 7 7 8 9 10 11 12 13 14 15 16 16 17 18 19 20 21 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 42 43 44 45 46 51 52 53 54 55 56 57 58 59 60 61 66 67 68 69 74 75 76 77 78 78 79 80 81 82 83 84 85 86 87 88 88 89 90 91 94 95 96 97 98 99 100 101 102 103 104 105 106 107 108 109 114 115 116 
    ## score_2_arr =  5 6 7 8 9 10 11 12 17 18 19 20 21 22 23 24 25 26 31 32 33 34 35 36 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 57 58 59 60 61 61 62 63 64 65 66 67 68 69 70 71 71 72 73 74 74 75 76 77 78 83 84 85 86 87 88 89 90 91 92 93 98 99 100 101 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119 119 120 121

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 1 2 3 4 5 6 7 7 8 9 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 37 37 38 39 40 41 42 43 44 45 46 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 74 75 80 80 81 82 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 100 101 102 103 104 105 105 110 111 
    ## score_2_arr =  5 6 11 12 13 14 15 16 17 22 23 24 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 42 47 48 49 50 51 52 53 54 55 56 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 84 85 85 90 91 92 97 98 99 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 120 121 122 123 124 125 130 130 131

    ## [1] "inside evaluate"
    ## score_1_arr =  0 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 19 20 21 22 23 24 25 26 27 28 29 29 30 31 32 33 34 35 36 36 37 38 39 40 41 42 47 48 49 50 51 52 53 54 55 56 61 62 63 63 64 65 70 71 72 73 74 75 76 77 78 79 80 80 81 82 83 84 85 86 87 88 89 90 90 91 92 93 94 95 96 97 98 98 99 100 101 102 103 104 105 106 111 112 
    ## score_2_arr =  5 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 24 25 26 27 28 29 30 31 32 33 34 39 40 41 42 43 44 45 46 51 52 53 54 55 56 57 57 58 59 60 61 62 63 64 65 66 66 67 68 73 74 75 75 76 77 78 79 80 81 82 83 84 85 90 91 92 93 94 95 96 97 98 99 100 105 106 107 108 109 110 111 112 113 118 119 120 121 122 123 124 125 126 126 127

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 2 3 4 5 10 11 12 13 14 15 16 17 22 23 24 25 26 26 27 28 29 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 68 69 70 75 76 76 77 77 78 79 80 81 86 87 88 89 90 91 92 93 94 95 100 101 102 103 104 105 106 107 108 109 110 111 112 113 
    ## score_2_arr =  5 6 7 8 9 10 10 11 12 13 14 15 16 17 17 18 19 20 21 26 27 28 29 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 83 84 85 85 86 91 92 97 98 99 100 101 101 102 103 104 105 106 107 108 109 110 110 111 112 113 114 115 116 117 118 119 120 121 122 123

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 2 3 4 5 6 7 8 13 14 14 15 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 88 89 90 91 91 92 97 98 99 100 101 102 103 104 105 106 107 
    ## score_2_arr =  5 6 7 8 9 10 11 12 13 13 14 19 20 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 98 99 100 101 106 107 107 108 109 110 111 112 113 114 115 116 117

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 2 2 3 4 5 6 7 7 8 9 10 11 12 13 13 18 19 20 21 22 23 24 25 26 27 28 29 30 31 31 32 33 34 35 36 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 83 84 84 85 86 87 88 89 90 91 92 93 98 99 100 101 102 102 103 104 
    ## score_2_arr =  5 6 7 12 13 14 15 16 17 22 23 24 25 26 27 28 33 33 34 35 36 37 38 39 40 41 42 43 44 45 46 51 52 53 54 55 56 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 103 104 109 110 111 112 113 114 115 116 117 118 118 119 120 121 122 127 128 129

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 2 5 6 7 8 9 10 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 45 46 47 48 49 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 68 69 74 75 76 77 78 79 80 81 82 82 82 83 84 85 86 87 88 93 94 95 96 97 98 98 99 100 101 102 103 104 105 106 107 108 109 110 111 112 113 118 119 120 121 
    ## score_2_arr =  5 6 7 10 11 12 13 14 15 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 40 41 42 43 44 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 63 64 64 65 66 67 68 69 70 71 72 77 82 83 84 85 86 87 88 88 89 90 91 92 93 98 99 100 101 102 103 104 105 106 107 108 109 110 111 112 113 113 114 115 116

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 2 3 4 5 6 11 12 13 14 15 16 17 18 23 24 25 26 27 28 29 30 31 32 33 34 35 35 36 37 38 39 40 41 42 43 43 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 77 78 79 80 81 82 83 84 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 104 105 106 107 108 113 114 115 116 
    ## score_2_arr =  5 6 7 8 9 10 11 11 12 13 14 15 16 17 18 18 19 20 21 22 23 24 25 26 27 28 29 30 35 36 37 38 39 40 41 42 43 48 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 82 83 84 85 86 87 88 89 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 104 105 106 107 108 108 109 110 111

    tft_final_score <- temp[1]
    ad_final_score <- temp[2]

**Results** ![A graph showing two lines plots for titfortat score and
grim trigger score against
iterations](./plots/Tit%20for%20Tat%20vs%20Always%20Defect.png)

    temp <- play(tit_for_tat, random_strategy, "Tit for Tat", "Random", tft_final_score, rs_final_score)

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 9 10 15 18 21 24 24 27 30 35 38 41 41 46 46 51 54 57 60 63 66 69 69 70 75 75 76 77 82 85 90 90 91 92 97 100 103 106 111 116 119 122 122 123 124 125 126 127 132 132 133 136 136 141 144 149 152 155 158 161 162 167 167 172 172 177 180 183 186 189 192 192 192 193 194 199 199 204 207 210 210 213 216 219 222 225 228 231 234 235 240 240 240 245 248 248 249 
    ## score_2_arr =  3 6 9 14 15 15 18 21 24 29 32 35 35 38 41 46 46 51 51 54 57 60 63 66 69 74 75 75 80 81 82 82 85 85 90 91 92 92 95 98 101 101 101 104 107 112 113 114 115 116 117 117 122 123 126 131 131 134 134 137 140 143 146 147 147 152 152 157 157 160 163 166 169 172 177 182 183 184 184 189 189 192 195 200 203 206 209 212 215 218 221 224 225 225 230 235 235 238 243 244

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 15 16 17 20 23 24 25 26 27 30 31 32 32 33 36 37 38 41 41 42 45 48 51 54 55 56 57 58 59 62 65 66 67 72 75 78 79 79 82 83 86 87 88 93 96 97 98 99 100 103 106 107 110 113 116 117 118 121 124 125 126 127 130 133 134 137 138 139 142 145 146 147 150 153 154 155 160 161 162 165 165 168 169 170 171 174 175 178 179 182 185 188 191 196 199 202 
    ## score_2_arr =  3 6 9 12 15 16 17 20 23 24 25 26 27 30 31 32 37 38 41 42 43 46 51 52 55 58 61 64 65 66 67 68 69 72 75 76 77 77 80 83 84 89 92 93 96 97 98 98 101 102 103 104 105 108 111 112 115 118 121 122 123 126 129 130 131 132 135 138 139 142 143 144 147 150 151 152 155 158 159 160 160 161 162 165 170 173 174 175 176 179 180 183 184 187 190 193 196 196 199 202

    ## [1] "inside evaluate"
    ## score_1_arr =  0 5 8 11 11 12 17 17 22 22 27 30 30 31 32 37 40 40 43 43 48 51 54 57 57 58 63 66 66 71 71 72 77 80 80 81 82 87 90 93 96 99 102 102 103 104 105 110 113 113 114 115 120 123 126 126 131 131 132 137 137 138 139 144 144 145 150 153 156 159 164 164 164 169 172 175 175 180 183 183 184 189 189 194 197 200 203 203 208 213 216 219 219 220 221 226 226 231 234 235 
    ## score_2_arr =  5 5 8 11 16 17 17 22 22 27 27 30 35 36 37 37 40 45 48 53 53 56 59 62 67 68 68 71 76 76 81 82 82 85 90 91 92 92 95 98 101 104 107 112 113 114 115 115 118 123 124 125 125 128 131 136 136 141 142 142 147 148 149 149 154 155 155 158 161 164 164 169 174 174 177 180 185 185 188 193 194 194 199 199 202 205 208 213 213 213 216 219 224 225 226 226 231 231 234 235

    ## [1] "inside evaluate"
    ## score_1_arr =  1 4 7 10 11 12 15 18 21 24 27 28 29 30 31 32 35 38 41 44 47 50 51 52 55 58 59 62 65 68 69 70 71 74 75 76 77 80 81 84 87 90 93 96 99 100 103 106 109 109 110 113 116 116 119 122 123 124 125 128 129 132 133 136 137 138 139 142 147 150 151 154 155 156 156 157 160 165 166 169 170 173 176 179 180 183 186 187 188 191 192 193 194 197 200 201 202 205 208 211 
    ## score_2_arr =  1 4 7 10 11 12 15 18 21 24 27 28 29 30 31 32 35 38 41 44 47 50 51 52 55 58 59 62 65 68 69 70 71 74 75 76 77 80 81 84 87 90 93 96 99 100 103 106 109 114 115 118 121 126 129 132 133 134 135 138 139 142 143 146 147 148 149 152 152 155 156 159 160 161 166 167 170 170 171 174 175 178 181 184 185 188 191 192 193 196 197 198 199 202 205 206 207 210 213 216

    ## [1] "inside evaluate"
    ## score_1_arr =  3 4 9 9 10 15 20 20 25 25 30 33 36 39 39 40 45 48 48 49 49 50 51 56 56 61 61 62 67 67 72 75 75 76 77 78 79 80 85 85 90 93 98 98 103 106 109 112 115 116 121 124 124 129 132 135 138 138 143 148 151 151 152 153 158 161 164 167 170 173 173 178 181 186 187 192 195 195 196 201 201 202 207 210 213 213 213 214 219 224 227 227 232 232 237 240 243 243 248 251 
    ## score_2_arr =  3 4 4 9 10 10 10 15 15 20 20 23 26 29 34 35 35 38 43 44 49 50 51 51 56 56 61 62 62 67 67 70 75 76 77 78 79 80 80 85 85 88 88 93 93 96 99 102 105 106 106 109 114 114 117 120 123 128 128 128 131 136 137 138 138 141 144 147 150 153 158 158 161 161 162 162 165 170 171 171 176 177 177 180 183 188 193 194 194 194 197 202 202 207 207 210 213 218 218 221

    ## [1] "inside evaluate"
    ## score_1_arr =  3 8 9 10 11 12 13 14 17 18 21 24 29 30 33 38 39 42 43 46 47 48 49 50 53 58 63 64 67 70 71 72 73 76 79 80 83 86 87 87 90 91 92 93 96 99 99 102 105 110 111 114 119 119 120 123 126 127 130 133 136 137 140 141 144 147 150 151 152 153 154 157 158 161 162 165 168 169 169 170 171 172 175 178 181 182 185 186 189 192 195 196 197 197 200 201 202 203 204 204 
    ## score_2_arr =  3 3 4 5 6 7 8 9 12 13 16 19 19 20 23 23 24 27 28 31 32 33 34 35 38 38 38 39 42 45 46 47 48 51 54 55 58 61 62 67 70 71 72 73 76 79 84 87 90 90 91 94 94 99 100 103 106 107 110 113 116 117 120 121 124 127 130 131 132 133 134 137 138 141 142 145 148 149 154 155 156 157 160 163 166 167 170 171 174 177 180 181 182 187 190 191 192 193 194 199

    ## [1] "inside evaluate"
    ## score_1_arr =  3 3 4 9 9 10 15 18 21 24 24 25 26 31 36 39 39 40 41 41 46 46 51 51 52 53 58 61 61 66 69 72 75 78 81 81 84 84 89 89 94 94 95 100 100 101 102 105 108 108 113 113 116 116 117 118 123 126 126 127 128 133 136 139 139 140 145 145 146 146 151 154 157 160 160 161 162 167 167 172 172 173 178 181 181 186 189 189 190 195 195 196 197 198 203 206 206 211 214 217 
    ## score_2_arr =  3 8 9 9 14 15 15 18 21 24 29 30 31 31 31 34 39 40 41 46 46 51 51 56 57 58 58 61 66 66 69 72 75 78 81 86 89 94 94 99 99 104 105 105 110 111 112 115 118 123 123 128 131 136 137 138 138 141 146 147 148 148 151 154 159 160 160 165 166 171 171 174 177 180 185 186 187 187 192 192 197 198 198 201 206 206 209 214 215 215 220 221 222 223 223 226 231 231 234 237

    ## [1] "inside evaluate"
    ## score_1_arr =  3 4 5 8 11 12 15 18 19 20 23 26 31 31 34 37 42 45 48 51 54 57 60 63 64 65 68 71 74 79 80 83 86 89 90 90 93 96 101 101 104 107 110 113 114 115 116 117 122 125 126 127 128 131 136 137 140 141 142 147 148 151 154 157 160 163 163 164 165 168 171 172 175 178 181 182 185 186 189 192 192 193 194 195 196 199 200 203 206 207 210 211 214 215 218 219 220 223 224 227 
    ## score_2_arr =  3 4 5 8 11 12 15 18 19 20 23 26 26 31 34 37 37 40 43 46 49 52 55 58 59 60 63 66 69 69 70 73 76 79 80 85 88 91 91 96 99 102 105 108 109 110 111 112 112 115 116 117 118 121 121 122 125 126 127 127 128 131 134 137 140 143 148 149 150 153 156 157 160 163 166 167 170 171 174 177 182 183 184 185 186 189 190 193 196 197 200 201 204 205 208 209 210 213 214 217

    tft_final_score <- temp[1]
    rs_final_score <- temp[2]

**Results** ![A graph showing two lines plots for titfortat score and
grim trigger score against
iterations](./plots/Tit%20for%20Tat%20vs%20Random.png)

### Grim Trigger

    temp <- play(grim_trigger, always_cooperate, "Grim Trigger", "Always Co-operate", gt_final_score, ac_final_score)

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 15 18 21 21 24 27 30 33 36 39 42 45 48 51 54 57 60 63 66 69 69 72 75 78 81 84 87 90 93 96 99 102 105 108 111 114 117 120 123 126 126 129 132 135 138 141 144 147 150 150 153 156 159 162 165 165 165 168 171 174 179 182 185 188 191 194 197 200 203 206 209 212 215 218 221 224 227 230 233 236 239 242 245 248 251 254 257 260 263 266 269 272 275 278 281 284 
    ## score_2_arr =  3 6 9 12 15 18 21 26 29 32 35 38 41 44 47 50 53 56 59 62 65 68 71 74 79 82 85 88 91 94 97 100 103 106 109 112 115 118 121 124 127 130 133 136 141 144 147 150 153 156 159 162 165 170 173 176 179 182 185 190 195 198 201 204 204 207 210 213 216 219 222 225 228 231 234 237 240 243 246 249 252 255 258 261 264 267 270 273 276 279 282 285 288 291 294 297 300 303 306 309

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 54 57 60 63 66 69 72 75 78 81 84 87 90 93 96 99 102 105 108 111 114 117 120 123 126 129 132 135 138 141 144 147 150 155 158 161 164 167 170 173 176 179 182 185 188 191 194 197 200 203 206 209 212 215 218 221 224 227 230 235 238 241 244 247 250 253 256 259 262 265 268 271 274 277 280 283 286 289 292 295 298 301 304 
    ## score_2_arr =  3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 54 57 60 63 66 69 72 75 78 81 84 87 90 93 96 99 102 105 108 111 114 117 120 123 126 129 132 135 138 141 144 147 150 150 153 156 159 162 165 168 171 174 177 180 183 186 189 192 195 198 201 204 207 210 213 216 219 222 225 225 228 231 234 237 240 243 246 249 252 255 258 261 264 267 270 273 276 279 282 285 288 291 294

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 17 17 20 23 26 29 32 35 38 38 41 46 49 49 52 55 58 61 64 69 72 75 78 81 84 87 90 93 96 99 102 105 108 111 114 117 120 123 126 131 136 137 140 143 146 151 154 157 160 163 166 169 172 175 178 181 184 187 190 193 196 199 202 205 208 211 214 217 220 223 226 229 232 232 235 238 241 244 247 250 253 258 261 264 267 270 273 276 279 282 287 290 293 296 296 299 
    ## score_2_arr =  3 6 9 12 12 17 20 23 26 29 32 35 38 43 46 46 49 54 57 60 63 66 69 69 72 75 78 81 84 87 90 93 96 99 102 105 108 111 114 117 120 123 126 126 126 127 130 133 136 136 139 142 145 148 151 154 157 160 163 166 169 172 175 178 181 184 187 190 193 196 199 202 205 208 211 214 217 222 225 228 231 234 237 240 243 243 246 249 252 255 258 261 264 267 267 270 273 276 281 284

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 54 57 60 63 63 66 69 72 75 78 83 86 89 92 95 98 101 104 104 107 110 113 116 119 124 124 127 130 133 136 139 142 143 146 146 149 152 155 158 161 164 167 170 173 176 181 184 187 190 193 196 199 202 205 205 210 213 216 216 219 222 225 228 231 234 237 240 243 246 249 252 255 258 261 264 269 272 272 275 278 283 286 289 
    ## score_2_arr =  3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 54 57 60 63 68 71 74 77 80 83 83 86 89 92 95 98 101 104 109 112 115 118 121 124 124 129 132 135 138 141 144 147 148 151 156 159 162 165 168 171 174 177 180 183 186 186 189 192 195 198 201 204 207 210 215 215 218 221 226 229 232 235 238 241 244 247 250 253 256 259 262 265 268 271 274 274 277 282 285 288 288 291 294

    ## [1] "inside evaluate"
    ## score_1_arr =  3 8 11 14 17 17 20 23 26 29 32 35 38 41 44 47 50 53 56 59 62 65 68 68 71 74 77 80 80 83 86 89 92 95 95 98 101 104 107 110 113 116 121 124 129 132 135 135 138 141 144 147 150 153 156 159 162 165 168 171 174 177 180 180 185 188 193 196 199 202 205 208 211 214 217 220 223 226 229 232 232 235 238 241 244 247 250 253 256 259 262 262 265 268 271 274 277 280 283 286 
    ## score_2_arr =  3 3 6 9 12 17 20 23 26 29 32 35 38 41 44 47 50 53 56 59 62 65 68 73 76 79 82 85 90 93 96 99 102 105 110 113 116 119 122 125 128 131 131 134 134 137 140 145 148 151 154 157 160 163 166 169 172 175 178 181 184 187 190 195 195 198 198 201 204 207 210 213 216 219 222 225 228 231 234 237 242 245 248 251 254 257 260 263 266 269 272 277 280 283 286 289 292 295 298 301

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 15 18 21 24 27 32 35 38 41 44 47 50 53 56 59 62 67 70 70 73 73 76 79 82 85 88 91 94 97 100 103 103 106 111 114 117 120 123 126 129 132 135 138 141 144 147 150 153 156 159 164 167 170 175 178 181 184 187 190 193 196 199 202 207 210 213 216 219 222 225 228 231 234 237 240 243 246 249 252 252 255 258 261 264 264 267 270 273 276 279 282 285 288 291 294 297 
    ## score_2_arr =  3 6 9 12 15 18 21 24 27 27 30 33 36 39 42 45 48 51 54 57 57 60 65 68 73 76 79 82 85 88 91 94 97 100 103 108 111 111 114 117 120 123 126 129 132 135 138 141 144 147 150 153 156 159 159 162 165 165 168 171 174 177 180 183 186 189 192 192 195 198 201 204 207 210 213 216 219 222 225 228 231 234 237 242 245 248 251 254 259 262 265 268 271 274 277 280 283 286 289 292

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 54 57 60 63 66 69 72 75 78 81 84 87 90 93 96 99 102 105 108 111 116 119 119 124 127 132 135 138 141 144 147 150 153 156 159 162 165 165 168 171 174 177 180 183 186 189 192 195 198 201 204 207 210 213 216 219 222 225 225 228 231 234 237 240 243 246 249 252 255 258 261 264 267 270 273 276 279 282 285 288 291 294 297 
    ## score_2_arr =  3 6 9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 54 57 60 63 66 69 72 75 78 81 84 87 90 93 96 99 102 105 108 111 111 114 119 119 122 122 125 128 131 134 137 140 143 146 149 152 155 160 163 166 169 172 175 178 181 184 187 190 193 196 199 202 205 208 211 214 217 220 225 228 231 234 237 240 243 246 249 252 255 258 261 264 267 270 273 276 279 282 285 288 291 294 297

    ## [1] "inside evaluate"
    ## score_1_arr =  3 3 6 9 12 15 18 21 24 27 30 33 36 39 39 42 45 48 51 54 57 60 63 66 69 69 72 75 80 83 86 89 92 95 98 101 104 107 110 113 116 119 122 125 128 131 134 137 140 143 146 146 149 149 152 157 160 160 163 166 169 174 179 182 185 188 191 194 197 200 203 206 209 212 215 218 219 222 225 228 231 234 237 240 243 246 249 252 255 258 261 264 267 270 273 276 279 280 283 286 
    ## score_2_arr =  3 8 11 14 17 20 23 26 29 32 35 38 41 44 49 52 55 58 61 64 67 70 73 76 79 84 87 90 90 93 96 99 102 105 108 111 114 117 120 123 126 129 132 135 138 141 144 147 150 153 156 161 164 169 172 172 175 180 183 186 189 189 189 192 195 198 201 204 207 210 213 216 219 222 225 228 229 232 235 238 241 244 247 250 253 256 259 262 265 268 271 274 277 280 283 286 289 290 293 296

    gt_final_score <- temp[1]
    ac_final_score <- temp[2]

**Results** ![A graph showing two lines plots for grim trigger score and
always co-operate score against
iterations](./plots/Grim%20Trigger%20vs%20Always%20Co-operate.png)

    temp <- play(grim_trigger, always_defect, "Grim Trigger", "Always Defect", gt_final_score, ad_final_score)

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 2 2 3 4 5 5 6 7 8 9 10 11 11 12 13 14 15 16 17 18 19 24 25 26 27 28 29 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 55 56 57 58 59 60 60 60 61 62 67 68 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 
    ## score_2_arr =  5 6 7 12 13 14 15 20 21 22 23 24 25 26 31 32 33 34 35 36 37 38 39 39 40 41 42 43 44 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 80 81 82 83 84 85 90 95 96 97 97 98 98 99 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 119 120 121 122 123 124 125 126 127 128 129 130 131 132 133

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 2 3 4 5 6 7 8 9 10 11 12 12 13 14 15 16 17 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 61 62 63 64 65 70 71 72 73 74 75 76 77 78 79 80 81 82 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 106 107 108 109 110 111 112 113 
    ## score_2_arr =  5 6 7 8 9 10 11 12 13 14 15 16 17 22 23 24 25 26 27 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 71 72 73 74 75 75 76 77 78 79 80 81 82 83 84 85 86 87 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 101 102 103 104 105 106 107 108

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 2 3 4 4 5 6 7 8 9 10 11 12 13 18 19 20 21 22 23 24 25 26 27 28 29 29 29 30 31 32 33 34 35 35 35 36 37 38 39 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 64 65 66 67 68 69 70 71 72 73 74 75 76 77 77 78 79 79 80 81 82 83 88 89 90 91 92 93 94 95 96 97 98 103 103 104 105 106 
    ## score_2_arr =  5 6 7 8 9 14 15 16 17 18 19 20 21 22 23 23 24 25 26 27 28 29 30 31 32 33 34 39 44 45 46 47 48 49 50 55 60 61 62 63 64 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 89 90 91 92 93 94 95 96 97 98 99 100 101 102 107 108 109 114 115 116 117 118 118 119 120 121 122 123 124 125 126 127 128 128 133 134 135 136

    ## [1] "inside evaluate"
    ## score_1_arr =  1 2 3 4 5 6 7 12 13 14 15 16 17 22 23 24 25 26 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 55 56 57 62 63 64 65 66 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 91 92 93 94 95 96 97 98 99 100 101 102 103 104 105 106 107 107 108 109 114 115 116 117 117 118 119 120 
    ## score_2_arr =  1 2 3 4 5 6 7 7 8 9 10 11 12 12 13 14 15 16 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 45 46 47 47 48 49 50 51 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 97 98 99 99 100 101 102 107 108 109 110

    ## [1] "inside evaluate"
    ## score_1_arr =  3 4 5 6 7 8 9 9 10 11 11 12 13 14 15 16 17 18 19 24 25 26 27 28 29 29 30 31 31 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 51 52 53 54 54 55 56 57 58 59 60 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 
    ## score_2_arr =  3 4 5 6 7 8 9 14 15 16 21 22 23 24 25 26 27 28 29 29 30 31 32 33 34 39 40 41 46 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 76 77 78 79 84 85 86 87 88 89 90 95 96 97 98 99 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 116 117 118 119 120 121 122 123 124 125 126 127 128 129 130 131 132

    ## [1] "inside evaluate"
    ## score_1_arr =  3 4 9 10 11 12 12 17 18 19 20 21 21 22 23 24 25 26 27 28 29 34 35 36 37 38 39 40 41 42 43 48 49 49 50 51 52 53 54 55 56 57 58 59 60 61 62 62 63 64 65 66 67 72 73 74 75 76 77 78 79 80 81 82 83 84 89 89 89 94 95 96 101 102 103 104 105 110 111 112 113 114 115 116 117 118 118 119 120 121 122 123 124 125 126 131 132 133 134 135 
    ## score_2_arr =  3 4 4 5 6 7 12 12 13 14 15 16 21 22 23 24 25 26 27 28 29 29 30 31 32 33 34 35 36 37 38 38 39 44 45 46 47 48 49 50 51 52 53 54 55 56 57 62 63 64 65 66 67 67 68 69 70 71 72 73 74 75 76 77 78 79 79 84 89 89 90 91 91 92 93 94 95 95 96 97 98 99 100 101 102 103 108 109 110 111 112 113 114 115 116 116 117 118 119 120

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 2 3 4 5 6 7 8 9 10 11 12 13 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 36 37 38 38 38 39 40 41 42 43 44 45 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 73 74 75 76 77 78 79 80 81 82 83 84 85 86 86 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 104 109 110 
    ## score_2_arr =  5 6 7 8 9 10 11 12 13 14 15 16 17 18 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 41 42 43 48 53 54 55 56 57 58 59 60 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 78 79 80 81 82 83 84 85 86 87 88 89 90 91 96 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119 119 120

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 2 3 4 5 6 7 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 74 75 76 77 78 79 80 81 82 83 83 84 85 86 87 88 88 89 90 95 96 97 98 99 100 101 102 103 104 105 106 107 108 
    ## score_2_arr =  5 6 7 8 9 10 11 12 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 74 75 76 77 78 79 80 81 82 83 88 89 90 91 92 93 98 99 100 100 101 102 103 104 105 106 107 108 109 110 111 112 113

    gt_final_score <- temp[1]
    ad_final_score <- temp[2]

**Results** ![A graph showing two lines plots for grim trigger score and
always defect score against
iterations](./plots/Grim%20Trigger%20vs%20Always%20Defect.png)

    temp <- play(grim_trigger, random_strategy, "Grim Trigger", "Random", gt_final_score, rs_final_score)

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 15 15 16 21 26 31 36 41 46 47 48 49 50 51 52 57 62 63 68 69 74 79 80 81 82 83 84 89 90 95 100 101 102 107 112 117 122 127 128 129 134 135 136 137 142 143 148 153 154 155 156 161 162 163 168 168 169 174 175 178 183 188 189 194 199 200 201 206 211 211 216 221 222 227 232 232 237 242 247 252 255 256 257 262 267 268 273 274 275 276 281 284 289 292 297 298 
    ## score_2_arr =  3 6 9 12 15 20 21 21 21 21 21 21 21 22 23 24 25 26 27 27 27 28 28 29 29 29 30 31 32 33 34 34 35 35 35 36 37 37 37 37 37 37 38 39 39 40 41 42 42 43 43 43 44 45 46 46 47 48 48 53 54 54 55 58 58 58 59 59 59 60 61 61 61 66 66 66 67 67 67 72 72 72 72 72 75 76 77 77 77 78 78 79 80 81 81 84 84 87 87 88

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 2 3 8 13 14 15 20 25 26 27 28 33 38 41 41 42 43 48 49 54 59 60 65 65 66 67 72 73 74 79 84 85 86 91 96 101 106 111 112 117 118 123 128 129 134 135 140 145 146 147 148 153 154 159 160 161 162 167 168 169 170 173 174 175 175 180 181 186 191 196 197 198 199 200 201 202 203 204 209 210 215 216 221 226 227 232 233 238 239 244 249 250 251 252 253 258 263 268 
    ## score_2_arr =  5 6 7 8 8 8 9 10 10 10 11 12 13 13 13 16 21 22 23 23 24 24 24 25 25 30 31 32 32 33 34 34 34 35 36 36 36 36 36 36 37 37 38 38 38 39 39 40 40 40 41 42 43 43 44 44 45 46 47 47 48 49 50 53 54 55 60 60 61 61 61 61 62 63 64 65 66 67 68 69 69 70 70 71 71 71 72 72 73 73 74 74 74 75 76 77 78 78 78 78

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 2 7 8 13 14 15 15 16 21 22 23 28 33 34 37 42 47 52 57 58 63 64 65 70 75 80 85 86 87 88 93 94 95 100 105 106 111 112 113 114 115 120 125 126 127 128 133 134 135 140 145 146 147 148 149 154 155 156 157 158 159 160 161 166 167 168 173 174 179 180 181 186 191 192 193 194 199 204 205 210 215 216 221 226 231 236 241 242 243 248 253 258 263 264 269 270 275 280 
    ## score_2_arr =  5 6 7 7 8 8 9 10 15 16 16 17 18 18 18 19 22 22 22 22 22 23 23 24 25 25 25 25 25 26 27 28 28 29 30 30 30 31 31 32 33 34 35 35 35 36 37 38 38 39 40 40 40 41 42 43 44 44 45 46 47 48 49 50 51 51 52 53 53 54 54 55 56 56 56 57 58 59 59 59 60 60 60 61 61 61 61 61 61 62 63 63 63 63 63 64 64 65 65 65

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 6 11 16 17 18 23 28 33 34 39 40 45 45 50 51 56 61 66 71 76 77 78 83 88 93 94 99 104 105 106 107 112 117 118 123 128 133 138 139 144 149 154 159 160 165 170 175 180 185 186 187 190 195 200 201 202 203 208 208 213 218 223 224 229 234 239 244 245 246 247 248 249 254 255 256 261 266 267 272 277 282 283 288 293 294 295 296 297 298 299 304 305 310 313 318 323 324 329 
    ## score_2_arr =  5 6 6 6 6 7 8 8 8 8 9 9 10 10 15 15 16 16 16 16 16 16 17 18 18 18 18 19 19 19 20 21 22 22 22 23 23 23 23 23 24 24 24 24 24 25 25 25 25 25 25 26 27 30 30 30 31 32 33 33 38 38 38 38 39 39 39 39 39 40 41 42 43 44 44 45 46 46 46 47 47 47 47 48 48 48 49 50 51 52 53 54 54 55 55 58 58 58 59 59

    ## [1] "inside evaluate"
    ## score_1_arr =  0 5 10 11 16 17 22 27 28 33 34 35 40 45 46 47 48 53 58 63 68 73 78 79 84 89 90 93 94 95 100 105 110 115 120 125 126 127 128 129 134 135 136 141 142 147 148 149 150 155 160 161 166 171 171 172 177 182 187 188 193 194 199 200 205 206 211 216 221 222 227 228 233 234 235 240 245 250 251 256 257 262 263 264 269 274 279 284 289 290 291 292 293 298 299 304 309 314 319 320 
    ## score_2_arr =  5 5 5 6 6 7 7 7 8 8 9 10 10 10 11 12 13 13 13 13 13 13 13 14 14 14 15 18 19 20 20 20 20 20 20 20 21 22 23 24 24 25 26 26 27 27 28 29 30 30 30 31 31 31 36 37 37 37 37 38 38 39 39 40 40 41 41 41 41 42 42 43 43 44 45 45 45 45 46 46 47 47 48 49 49 49 49 49 49 50 51 52 53 53 54 54 54 54 54 55

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 7 8 11 12 13 14 15 20 25 26 29 34 39 42 43 48 49 54 54 55 56 61 62 67 72 73 78 83 86 91 92 97 100 101 106 111 112 113 118 119 124 125 125 125 130 135 140 145 145 146 151 152 157 162 163 168 169 170 175 180 181 182 183 188 193 198 203 208 209 214 215 216 217 218 219 224 225 230 231 236 237 238 239 244 245 250 251 252 253 258 259 260 261 262 263 268 269 270 
    ## score_2_arr =  3 6 7 8 11 12 13 14 15 15 15 16 19 19 19 22 23 23 24 24 29 30 31 31 32 32 32 33 33 33 36 36 37 37 40 41 41 41 42 43 43 44 44 45 50 55 55 55 55 55 60 61 61 62 62 62 63 63 64 65 65 65 66 67 68 68 68 68 68 68 69 69 70 71 72 73 74 74 75 75 76 76 77 78 79 79 80 80 81 82 83 83 84 85 86 87 88 88 89 90

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 6 11 12 13 14 15 16 21 22 27 28 33 34 39 44 45 50 51 52 53 54 55 56 61 62 67 68 73 78 78 79 80 83 84 85 86 91 92 97 98 103 104 105 106 111 116 117 118 123 128 129 130 131 131 132 133 134 135 140 141 146 147 148 153 154 155 156 157 158 161 162 167 172 173 178 179 180 181 181 182 187 188 189 194 195 196 201 201 202 207 208 209 214 215 220 221 222 227 
    ## score_2_arr =  5 6 6 6 7 8 9 10 11 11 12 12 13 13 14 14 14 15 15 16 17 18 19 20 21 21 22 22 23 23 23 28 29 30 33 34 35 36 36 37 37 38 38 39 40 41 41 41 42 43 43 43 44 45 46 51 52 53 54 55 55 56 56 57 58 58 59 60 61 62 63 66 67 67 67 68 68 69 70 71 76 77 77 78 79 79 80 81 81 86 87 87 88 89 89 90 90 91 92 92

    ## [1] "inside evaluate"
    ## score_1_arr =  0 1 2 3 4 9 9 10 15 16 21 26 27 28 33 34 39 40 45 50 55 60 61 66 71 72 73 74 79 80 85 90 91 92 92 97 98 103 104 105 110 111 116 121 126 131 132 133 134 135 140 145 150 155 160 161 162 163 168 173 178 179 180 181 184 189 190 195 200 203 208 209 210 211 212 217 222 223 224 229 234 235 236 241 242 247 252 253 254 259 260 261 262 267 268 273 278 283 284 289 
    ## score_2_arr =  5 6 7 8 9 9 14 15 15 16 16 16 17 18 18 19 19 20 20 20 20 20 21 21 21 22 23 24 24 25 25 25 26 27 32 32 33 33 34 35 35 36 36 36 36 36 37 38 39 40 40 40 40 40 40 41 42 43 43 43 43 44 45 46 49 49 50 50 50 53 53 54 55 56 57 57 57 58 59 59 59 60 61 61 62 62 62 63 64 64 65 66 67 67 68 68 68 68 69 69

    gt_final_score <- temp[1]
    rs_final_score <- temp[2]

**Results** ![A graph showing two lines plots for grim trigger score and
random score against
iterations](./plots/Grim%20Trigger%20vs%20Random.png)

### Always Co-operate

    temp <- play(always_cooperate, always_defect, "Always Co-operate", "Always Defect", ac_final_score, ad_final_score)

    ## [1] "inside evaluate"
    ## score_1_arr =  0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 5 5 5 5 5 5 5 5 5 5 6 6 6 6 6 6 6 6 6 7 7 7 7 7 7 7 7 7 7 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 13 13 13 14 14 14 14 14 14 14 14 14 14 
    ## score_2_arr =  5 10 15 20 25 30 35 40 45 50 55 60 65 70 75 80 85 90 95 100 105 110 115 120 125 130 135 140 145 150 155 160 165 170 170 175 180 185 190 195 200 205 210 215 216 221 226 231 236 241 246 251 256 257 262 267 272 277 282 287 292 297 302 305 310 315 320 325 330 335 340 345 350 355 360 365 370 375 380 385 390 395 400 405 410 415 420 423 428 433 434 439 444 449 454 459 464 469 474 479

    ## [1] "inside evaluate"
    ## score_1_arr =  0 0 0 0 0 0 0 0 0 0 0 0 0 1 6 6 6 6 6 9 9 9 9 9 9 9 9 9 9 9 10 10 10 10 10 10 10 10 10 10 10 10 10 10 11 11 11 11 11 11 11 11 11 11 11 11 11 11 11 11 11 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 12 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 16 16 
    ## score_2_arr =  5 10 15 20 25 30 35 40 45 50 55 60 65 66 66 71 76 81 86 89 94 99 104 109 114 119 124 129 134 139 140 145 150 155 160 165 170 175 180 185 190 195 200 205 206 211 216 221 226 231 236 241 246 251 256 261 266 271 276 281 286 287 292 297 302 307 312 317 322 327 332 337 342 347 352 357 362 367 372 377 380 385 390 395 400 405 410 415 420 425 430 435 440 445 450 455 460 465 466 471

    ## [1] "inside evaluate"
    ## score_1_arr =  0 0 0 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 6 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 8 8 8 9 9 9 9 9 9 9 9 9 12 12 12 12 15 16 16 16 16 16 19 19 19 20 20 23 23 26 26 27 27 27 27 27 
    ## score_2_arr =  5 10 15 18 23 28 33 38 43 48 53 58 63 68 73 78 83 88 93 98 103 108 113 118 123 128 133 138 143 148 151 152 157 162 167 172 177 182 187 192 197 202 207 212 217 222 227 232 237 242 247 252 257 262 267 272 277 282 287 292 297 302 307 312 313 318 323 324 329 334 339 344 349 354 359 364 367 372 377 382 385 386 391 396 401 406 409 414 419 420 425 428 433 436 441 442 447 452 457 462

    ## [1] "inside evaluate"
    ## score_1_arr =  0 0 0 0 0 0 0 1 1 2 2 2 2 2 3 3 3 3 3 3 3 3 4 4 4 4 4 4 4 4 4 4 4 4 4 4 7 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 11 11 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 17 17 17 17 17 17 17 
    ## score_2_arr =  5 10 15 20 25 30 35 36 41 42 47 52 57 62 63 68 73 78 83 88 93 98 99 104 109 114 119 124 129 134 139 144 149 154 159 164 167 170 175 180 185 190 195 200 205 210 215 220 225 230 235 240 245 250 255 260 265 270 275 280 285 290 295 300 305 306 311 314 319 324 329 334 339 344 349 354 359 364 369 374 379 384 389 394 399 404 409 414 419 424 429 434 439 442 447 452 457 462 467 472

    ## [1] "inside evaluate"
    ## score_1_arr =  0 0 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 10 10 10 10 10 10 10 10 11 11 11 11 11 11 11 11 11 11 11 11 11 11 11 11 11 11 11 11 11 14 14 14 14 14 14 14 14 14 14 14 14 14 14 
    ## score_2_arr =  5 10 15 20 25 30 35 40 45 46 51 56 61 66 71 76 81 86 91 96 101 106 111 116 121 126 129 134 139 144 149 154 159 164 169 174 179 184 189 194 199 202 207 212 217 222 227 232 237 242 247 252 257 262 267 272 277 280 285 290 295 300 305 310 315 316 321 326 331 336 341 346 351 356 361 366 371 376 381 386 391 396 401 406 411 416 419 424 429 434 439 444 449 454 459 464 469 474 479 484

    ## [1] "inside evaluate"
    ## score_1_arr =  0 0 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 4 4 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 6 6 6 6 6 6 6 6 6 6 6 6 6 6 9 9 9 9 9 12 12 12 12 12 12 12 12 12 12 12 12 12 15 
    ## score_2_arr =  5 10 15 20 25 30 35 40 45 46 51 56 61 66 71 76 81 86 91 96 101 106 109 114 119 124 129 134 139 144 149 154 155 160 165 170 175 180 185 190 195 200 205 210 215 220 225 230 235 240 245 250 255 260 265 270 275 280 285 290 295 300 305 310 315 320 325 326 331 336 341 346 351 356 361 366 371 376 381 386 391 394 399 404 409 414 417 422 427 432 437 442 447 452 457 462 467 472 477 480

    ## [1] "inside evaluate"
    ## score_1_arr =  0 0 0 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 4 4 4 4 4 7 7 7 8 8 8 8 8 8 8 8 8 8 11 11 11 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 17 17 17 17 17 17 17 17 22 27 27 27 27 27 27 27 27 27 27 27 27 27 30 30 30 30 30 33 33 33 33 
    ## score_2_arr =  5 10 15 18 23 28 33 38 43 48 53 58 63 68 73 78 83 88 93 98 103 108 113 118 123 128 133 138 143 148 153 154 159 164 169 174 177 182 187 188 193 198 203 208 213 218 223 228 233 236 241 246 249 254 259 264 269 274 279 284 289 294 299 304 309 314 319 324 329 332 337 342 347 352 357 362 367 367 367 372 377 382 387 392 397 402 407 412 417 422 427 430 435 440 445 450 453 458 463 468

    ## [1] "inside evaluate"
    ## score_1_arr =  0 0 3 3 3 6 6 6 6 6 6 6 6 6 6 7 7 7 7 7 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 9 9 9 9 9 9 9 9 10 10 10 10 10 10 10 10 10 10 11 12 12 12 12 12 12 12 12 15 15 16 16 21 22 22 22 25 25 25 25 25 25 25 25 25 25 25 25 25 25 25 25 25 26 26 26 26 26 26 26 26 26 26 26 26 
    ## score_2_arr =  5 10 13 18 23 26 31 36 41 46 51 56 61 66 71 72 77 82 87 92 93 98 103 108 113 118 123 128 133 138 143 148 153 158 163 168 169 174 179 184 189 194 199 204 205 210 215 220 225 230 235 240 245 250 251 252 257 262 267 272 277 282 287 290 295 296 301 301 302 307 312 315 320 325 330 335 340 345 350 355 360 365 370 375 380 385 390 395 396 401 406 411 416 421 426 431 436 441 446 451

    ac_final_score <- temp[1]
    ad_final_score <- temp[2]

**Results** ![A graph showing two lines plots for alays co-operate score
and always defect score against
iterations](./plots/Always%20Co-operate%20vs%20Always%20Defect.png)

    temp <- play(always_cooperate, random_strategy, "Always Co-operate", "Random", ac_final_score, rs_final_score)

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 12 15 18 21 21 24 27 27 30 30 33 36 36 39 42 42 42 45 45 48 51 54 54 57 57 60 63 63 63 66 69 72 72 75 78 79 79 80 83 88 88 93 93 96 99 99 99 99 102 105 105 105 108 111 111 111 114 117 117 117 120 123 123 123 123 123 126 126 129 129 129 132 135 135 135 135 135 138 141 144 147 147 150 153 153 156 156 156 159 159 159 159 159 162 165 165 168 
    ## score_2_arr =  3 6 9 12 15 18 21 26 29 32 37 40 45 48 51 56 59 62 67 72 75 80 83 86 89 94 97 102 105 108 113 118 121 124 127 132 135 138 139 144 145 148 148 153 153 158 161 164 169 174 179 182 185 190 195 198 201 206 211 214 217 222 227 230 233 238 243 248 253 256 261 264 269 274 277 280 285 290 295 300 303 306 309 312 317 320 323 328 331 336 341 344 349 354 359 364 367 370 375 378

    ## [1] "inside evaluate"
    ## score_1_arr =  0 3 3 3 6 6 6 6 9 12 12 12 12 15 15 18 23 28 28 31 31 34 37 37 37 37 37 38 38 38 38 41 41 44 44 44 47 47 47 47 50 53 53 56 56 59 59 62 62 65 65 68 71 71 74 74 74 77 77 77 80 83 86 86 89 92 92 95 98 101 101 104 107 110 113 116 116 116 119 122 122 125 128 131 131 131 131 134 134 134 137 140 143 146 149 149 152 157 157 157 
    ## score_2_arr =  5 8 13 18 21 26 31 36 39 42 47 52 57 60 65 68 68 68 73 76 81 84 87 92 97 102 107 108 113 118 123 126 131 134 139 144 147 152 157 162 165 168 173 176 181 184 189 192 197 200 205 208 211 216 219 224 229 232 237 242 245 248 251 256 259 262 267 270 273 276 281 284 287 290 293 296 301 306 309 312 317 320 323 326 331 336 341 344 349 354 357 360 363 366 369 374 377 377 382 387

    ## [1] "inside evaluate"
    ## score_1_arr =  0 3 6 9 12 12 15 15 18 21 21 24 27 27 27 27 27 27 27 30 30 30 33 33 33 33 36 39 42 42 45 48 48 51 54 57 60 60 60 60 60 60 60 60 63 66 67 67 70 71 71 71 71 74 74 74 75 75 75 78 78 81 81 81 81 81 81 84 84 87 90 95 98 101 101 104 104 107 107 112 115 115 115 118 121 126 126 126 126 126 126 129 132 132 135 135 138 141 144 144 
    ## score_2_arr =  5 8 11 14 17 22 25 30 33 36 41 44 47 52 57 62 67 72 77 80 85 90 93 98 103 108 111 114 117 122 125 128 133 136 139 142 145 150 155 160 165 170 175 180 183 186 187 192 195 196 201 206 211 214 219 224 225 230 235 238 243 246 251 256 261 266 271 274 279 282 285 285 288 291 296 299 304 307 312 312 315 320 325 328 331 331 336 341 346 351 356 359 362 367 370 375 378 381 384 389

    ## [1] "inside evaluate"
    ## score_1_arr =  3 3 6 6 9 9 12 15 18 19 22 22 22 22 22 22 25 28 28 31 31 34 37 38 38 38 41 41 44 47 47 50 53 53 56 56 59 62 62 62 62 65 65 65 65 66 69 72 75 78 83 83 83 86 89 89 89 89 89 89 89 92 95 98 101 104 104 104 107 108 108 109 109 109 109 109 112 112 115 118 121 124 124 127 130 133 136 136 137 137 137 140 143 146 149 152 152 155 158 161 
    ## score_2_arr =  3 8 11 16 19 24 27 30 33 34 37 42 47 52 57 62 65 68 73 76 81 84 87 88 93 98 101 106 109 112 117 120 123 128 131 136 139 142 147 152 157 160 165 170 175 176 179 182 185 188 188 193 198 201 204 209 214 219 224 229 234 237 240 243 246 249 254 259 262 263 268 269 274 279 284 289 292 297 300 303 306 309 314 317 320 323 326 331 332 337 342 345 348 351 354 357 362 365 368 371

    ## [1] "inside evaluate"
    ## score_1_arr =  0 0 3 6 9 12 15 18 21 21 21 21 24 27 27 27 30 30 30 30 33 33 36 36 36 39 40 40 43 43 46 49 52 52 55 55 58 61 61 61 64 67 70 70 70 70 70 73 76 79 79 79 82 85 88 88 88 88 91 91 94 97 97 100 103 103 103 103 106 106 109 109 112 112 115 118 118 118 118 121 124 127 130 133 133 133 136 139 139 142 145 145 145 148 151 154 154 154 157 157 
    ## score_2_arr =  5 10 13 16 19 22 25 28 31 36 41 46 49 52 57 62 65 70 75 80 83 88 91 96 101 104 105 110 113 118 121 124 127 132 135 140 143 146 151 156 159 162 165 170 175 180 185 188 191 194 199 204 207 210 213 218 223 228 231 236 239 242 247 250 253 258 263 268 271 276 279 284 287 292 295 298 303 308 313 316 319 322 325 328 333 338 341 344 349 352 355 360 365 368 371 374 379 384 387 392

    ## [1] "inside evaluate"
    ## score_1_arr =  0 5 8 13 14 14 14 14 17 20 20 23 23 26 29 32 32 32 33 33 33 36 39 42 42 42 45 45 48 51 51 51 51 54 57 57 60 60 60 60 63 66 69 72 72 75 75 78 81 84 84 87 90 90 93 93 96 99 99 104 107 107 107 110 110 113 116 116 116 116 119 122 125 128 131 134 134 134 137 137 137 137 137 140 140 143 146 149 152 152 155 155 155 155 158 158 161 164 164 164 
    ## score_2_arr =  5 5 8 8 9 14 19 24 27 30 35 38 43 46 49 52 57 62 63 68 73 76 79 82 87 92 95 100 103 106 111 116 121 124 127 132 135 140 145 150 153 156 159 162 167 170 175 178 181 184 189 192 195 200 203 208 211 214 219 219 222 227 232 235 240 243 246 251 256 261 264 267 270 273 276 279 284 289 292 297 302 307 312 315 320 323 326 329 332 337 340 345 350 355 358 363 366 369 374 379

    ## [1] "inside evaluate"
    ## score_1_arr =  3 6 9 10 13 13 16 19 22 25 26 26 29 29 32 33 34 34 37 37 37 37 37 40 40 40 40 43 43 46 46 49 49 49 52 55 55 58 61 66 69 72 72 75 78 81 86 86 89 92 95 95 95 95 98 101 101 104 107 112 115 118 121 124 127 127 127 127 130 133 133 133 136 139 142 145 145 145 148 151 151 154 157 162 165 168 168 171 174 177 177 177 180 180 183 186 186 186 191 191 
    ## score_2_arr =  3 6 9 10 13 18 21 24 27 30 31 36 39 44 47 48 49 54 57 62 67 72 77 80 85 90 95 98 103 106 111 114 119 124 127 130 135 138 141 141 144 147 152 155 158 161 161 166 169 172 175 180 185 190 193 196 201 204 207 207 210 213 216 219 222 227 232 237 240 243 248 253 256 259 262 265 270 275 278 281 286 289 292 292 295 298 303 306 309 312 317 322 325 330 333 336 341 346 346 351

    ## [1] "inside evaluate"
    ## score_1_arr =  3 3 6 9 9 12 12 12 15 15 18 18 21 24 24 24 24 24 24 27 27 30 33 36 39 39 42 42 45 45 48 48 51 54 57 57 57 57 60 60 60 63 66 69 69 72 72 72 75 78 81 81 84 84 87 87 87 87 90 93 96 96 96 99 99 102 105 108 108 108 111 112 115 115 118 121 121 124 127 127 127 130 133 133 136 139 140 140 141 144 144 144 147 147 150 153 156 159 159 162 
    ## score_2_arr =  3 8 11 14 19 22 27 32 35 40 43 48 51 54 59 64 69 74 79 82 87 90 93 96 99 104 107 112 115 120 123 128 131 134 137 142 147 152 155 160 165 168 171 174 179 182 187 192 195 198 201 206 209 214 217 222 227 232 235 238 241 246 251 254 259 262 265 268 273 278 281 282 285 290 293 296 301 304 307 312 317 320 323 328 331 334 335 340 341 344 349 354 357 362 365 368 371 374 379 382

    ac_final_score <- temp[1]
    rs_final_score <- temp[2]

**Results** ![A graph showing two lines plots for alays co-operate score
and random score against
iterations](./plots/Always%20Co-operate%20vs%20Random.png)

### Always Defect

    temp <- play(always_defect, random_strategy, "Always Defect", "Random", ad_final_score, rs_final_score)

    ## [1] "inside evaluate"
    ## score_1_arr =  1 6 11 12 17 22 23 24 25 28 29 34 37 38 39 42 47 48 53 58 59 60 61 66 71 76 81 86 91 92 97 102 102 103 108 109 110 111 116 117 118 119 120 125 126 131 132 137 138 143 144 145 150 151 152 157 162 163 168 173 174 175 180 185 186 191 196 201 206 207 212 213 218 219 224 229 234 235 240 241 246 247 248 249 254 259 260 261 262 267 272 273 278 283 284 289 290 295 296 297 
    ## score_2_arr =  1 1 1 2 2 2 3 4 5 8 9 9 12 13 14 17 17 18 18 18 19 20 21 21 21 21 21 21 21 22 22 22 27 28 28 29 30 31 31 32 33 34 35 35 36 36 37 37 38 38 39 40 40 41 42 42 42 43 43 43 44 45 45 45 46 46 46 46 46 47 47 48 48 49 49 49 49 50 50 51 51 52 53 54 54 54 55 56 57 57 57 58 58 58 59 59 60 60 61 62

    ## [1] "inside evaluate"
    ## score_1_arr =  1 6 7 8 9 14 19 20 21 26 27 28 29 34 39 40 45 50 55 56 61 62 63 68 69 70 75 80 85 86 91 94 95 100 105 110 111 111 116 117 118 123 126 127 128 133 138 143 143 148 149 150 151 156 157 162 163 164 169 174 179 180 181 186 187 188 193 198 203 208 213 214 215 216 219 220 225 230 231 236 237 242 243 248 249 250 255 256 259 264 269 274 279 280 281 282 287 290 295 296 
    ## score_2_arr =  1 1 2 3 4 4 4 5 6 6 7 8 9 9 9 10 10 10 10 11 11 12 13 13 14 15 15 15 15 16 16 19 20 20 20 20 21 26 26 27 28 28 31 32 33 33 33 33 38 38 39 40 41 41 42 42 43 44 44 44 44 45 46 46 47 48 48 48 48 48 48 49 50 51 54 55 55 55 56 56 57 57 58 58 59 60 60 61 64 64 64 64 64 65 66 67 67 70 70 71

    ## [1] "inside evaluate"
    ## score_1_arr =  5 6 7 8 9 10 15 20 21 26 27 32 33 34 35 36 37 38 39 40 45 46 47 48 49 54 59 64 69 70 71 76 81 86 87 92 93 94 95 100 101 106 107 112 113 118 123 124 125 130 135 140 141 146 151 152 153 154 155 155 160 165 170 171 176 177 178 179 180 181 186 191 196 201 202 203 204 205 210 211 212 217 218 221 226 231 232 233 238 239 244 249 254 259 260 261 266 271 276 277 
    ## score_2_arr =  0 1 2 3 4 5 5 5 6 6 7 7 8 9 10 11 12 13 14 15 15 16 17 18 19 19 19 19 19 20 21 21 21 21 22 22 23 24 25 25 26 26 27 27 28 28 28 29 30 30 30 30 31 31 31 32 33 34 35 40 40 40 40 41 41 42 43 44 45 46 46 46 46 46 47 48 49 50 50 51 52 52 53 56 56 56 57 58 58 59 59 59 59 59 60 61 61 61 61 62

    ## [1] "inside evaluate"
    ## score_1_arr =  1 6 7 12 12 17 22 27 32 37 38 43 48 49 50 51 52 57 62 67 68 73 74 79 84 85 86 87 88 89 94 95 96 97 102 107 107 108 113 114 119 124 129 134 139 144 149 150 151 152 153 154 155 160 161 166 169 174 175 176 181 182 183 188 189 194 194 199 204 209 210 211 212 217 222 223 224 227 232 235 235 236 237 242 243 248 253 254 255 260 261 262 267 268 269 270 275 276 276 281 
    ## score_2_arr =  1 1 2 2 7 7 7 7 7 7 8 8 8 9 10 11 12 12 12 12 13 13 14 14 14 15 16 17 18 19 19 20 21 22 22 22 27 28 28 29 29 29 29 29 29 29 29 30 31 32 33 34 35 35 36 36 39 39 40 41 41 42 43 43 44 44 49 49 49 49 50 51 52 52 52 53 54 57 57 60 65 66 67 67 68 68 68 69 70 70 71 72 72 73 74 75 75 76 81 81

    ## [1] "inside evaluate"
    ## score_1_arr =  1 2 7 12 17 18 23 24 29 34 35 36 37 38 39 40 41 42 47 52 53 58 63 68 69 74 75 80 81 86 87 92 93 94 95 95 96 97 98 103 104 109 110 111 112 117 122 123 124 127 132 137 140 145 150 150 155 155 160 165 166 171 172 173 174 175 180 180 185 186 189 190 191 196 201 206 211 216 221 226 227 228 229 230 231 236 241 242 243 248 253 254 255 260 265 270 271 272 277 282 
    ## score_2_arr =  1 2 2 2 2 3 3 4 4 4 5 6 7 8 9 10 11 12 12 12 13 13 13 13 14 14 15 15 16 16 17 17 18 19 20 25 26 27 28 28 29 29 30 31 32 32 32 33 34 37 37 37 40 40 40 45 45 50 50 50 51 51 52 53 54 55 55 60 60 61 64 65 66 66 66 66 66 66 66 66 67 68 69 70 71 71 71 72 73 73 73 74 75 75 75 75 76 77 77 77

    ## [1] "inside evaluate"
    ## score_1_arr =  5 10 15 18 18 23 24 25 26 27 27 32 37 42 47 48 53 58 59 60 65 70 75 76 79 80 85 86 87 92 97 102 103 104 105 110 115 116 117 122 127 132 133 138 143 144 147 148 153 154 155 160 161 166 167 168 169 170 171 176 181 182 183 188 193 194 195 200 205 210 211 212 217 218 223 224 225 226 231 232 233 238 238 243 244 249 254 255 256 261 266 271 272 277 278 279 280 281 286 287 
    ## score_2_arr =  0 0 0 3 8 8 9 10 11 12 17 17 17 17 17 18 18 18 19 20 20 20 20 21 24 25 25 26 27 27 27 27 28 29 30 30 30 31 32 32 32 32 33 33 33 34 37 38 38 39 40 40 41 41 42 43 44 45 46 46 46 47 48 48 48 49 50 50 50 50 51 52 52 53 53 54 55 56 56 57 58 58 63 63 64 64 64 65 66 66 66 66 67 67 68 69 70 71 71 72

    ## [1] "inside evaluate"
    ## score_1_arr =  3 8 13 14 15 16 21 26 27 28 29 30 35 40 41 46 51 56 61 62 67 72 77 82 87 88 89 90 91 92 93 98 99 104 109 110 111 112 115 120 121 122 127 132 137 138 143 148 149 150 155 160 161 166 171 172 173 174 179 184 189 190 195 200 205 210 215 216 221 224 225 230 235 236 237 242 247 252 253 254 255 256 261 266 271 276 281 286 287 288 293 298 303 308 313 318 323 328 329 330 
    ## score_2_arr =  3 3 3 4 5 6 6 6 7 8 9 10 10 10 11 11 11 11 11 12 12 12 12 12 12 13 14 15 16 17 18 18 19 19 19 20 21 22 25 25 26 27 27 27 27 28 28 28 29 30 30 30 31 31 31 32 33 34 34 34 34 35 35 35 35 35 35 36 36 39 40 40 40 41 42 42 42 42 43 44 45 46 46 46 46 46 46 46 47 48 48 48 48 48 48 48 48 48 49 50

    ## [1] "inside evaluate"
    ## score_1_arr =  1 6 11 16 21 22 25 26 31 34 35 40 45 46 51 54 59 60 61 66 67 68 73 78 83 84 85 86 87 92 93 98 103 104 105 106 107 107 112 113 114 119 120 121 122 127 128 129 130 130 135 136 141 142 147 148 153 153 158 159 164 169 174 175 180 185 186 191 192 195 200 205 210 211 216 221 222 227 232 233 238 239 240 245 246 247 252 257 262 263 264 265 266 267 268 273 274 275 280 281 
    ## score_2_arr =  1 1 1 1 1 2 5 6 6 9 10 10 10 11 11 14 14 15 16 16 17 18 18 18 18 19 20 21 22 22 23 23 23 24 25 26 27 32 32 33 34 34 35 36 37 37 38 39 40 45 45 46 46 47 47 48 48 53 53 54 54 54 54 55 55 55 56 56 57 60 60 60 60 61 61 61 62 62 62 63 63 64 65 65 66 67 67 67 67 68 69 70 71 72 73 73 74 75 75 76

    ad_final_score <- temp[1]
    rs_final_score <- temp[2]

**Results** ![A graph showing two lines plots for always defect score
and random score against
iterations](./plots/Always%20Defect%20vs%20Random.png)

### Comparison

    cat("tft_final_score = ", tft_final_score, "\n")

    ## tft_final_score =  933

    cat("gt_final_score = ", gt_final_score, "\n")

    ## gt_final_score =  968

    cat("ac_final_score = ", ac_final_score, "\n")

    ## ac_final_score =  784

    cat("ad_final_score = ", ad_final_score, "\n")

    ## ad_final_score =  956

    cat("rs_final_score = ", rs_final_score, "\n")

    ## rs_final_score =  744

    # Standardizing the scores
    mean_x <- mean(c(tft_final_score, gt_final_score, ac_final_score, ad_final_score, rs_final_score))
    var_x <- var(c(tft_final_score, gt_final_score, ac_final_score, ad_final_score, rs_final_score))
    tft <- (tft_final_score - mean_x) / var_x
    gt <- (gt_final_score - mean_x) / var_x
    ac <- (ac_final_score - mean_x) / var_x
    ad <- (ad_final_score - mean_x) / var_x
    rs <- (rs_final_score - mean_x) / var_x

    png("comparison.png", width=1200, height=600)

    data <- data.frame(
      x = c("Tit for Tat", "Grim Trigger", "Always Co-operate", "Always Defect", "Random"),
      y = c(tft, gt, ac, ad, rs)
    )

    ggplot(data, aes(x = x, y = y)) + 
      geom_segment(aes(x = x, xend = x, y = 0, yend = y), size = 2, color = "blue", linetype = "dotdash") + 
      geom_point(size=5) + 
      labs(x = "Strategy", y = "Final Score") +
      theme_minimal() +
      theme(
        axis.text.x = element_text(size = 16),     # x-axis label size
        axis.text.y = element_text(size = 14),     # y-axis label size
        axis.title.x = element_text(size = 18),    # x-axis title size
        axis.title.y = element_text(size = 18),    # y-axis title size
        plot.title = element_text(size = 20, face = "bold")
      
      )

    dev.off()

    ## pdf 
    ##   2

**Results** ![A lollipop chart showing each strategy’s total
point](comparison.png)

<br> <br> <br> <br> <br>
