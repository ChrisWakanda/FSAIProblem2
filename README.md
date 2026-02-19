# Mastermind AI Agent

This repository contains a Python implementation of a rational agent designed to solve the Mastermind game. The agent uses a **Constraint Satisfaction** approach to identify the secret code within a limited number of guesses (typically < 6).

## Explanation (Question b)

The agent does not guess randomly; it maintains a State Space of all possible remaining codes and iteratively prunes this state based on feedback. 

1.  **Initialization:**
    * The agent begins with a search space ($S$) containing all 360 valid permutations of the 6 colors ($\{A, B, C, D, E, F\}$).

2.  **Guess Selection:**
    * The agent selects a guess ($g$) arbitrarily from the current set of valid possibilties ($S$).
    * *Constraint:* The agent never plays a move that is known to be impossible given previous evidence.

3.  **Feedback Function:**
    * After making a guess $g$ and receiving feedback in the form of Red ($r$) and White ($w$) pegs, the agent filters the search space $S$.
    * It simulates the game logic against every possible code $c \in S$:
        * If the secret code were $c$, would the guess $g$ produce exactly $r$ Red and $w$ White pegs?
    * **If No:** The candidate $c$ is logically not a possible solution with the evidence and is permanently removed from $S$.
    * **If Yes:** The candidate $c$ remains in $S$.

4.  **Final:**
    * This process strictly reduces the search space after every turn. The agent repeats this cycle until $|S| = 1$, at which point the solution is guaranteed.

## Performance
* **Minimum Guesses:** 1
* **Maximum Guesses:** 6
* **Average Guesses:** 4.122