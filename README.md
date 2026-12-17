# pokegym2

A human-like, neuro-symbolic AI agent that plays competitive Pokémon on a local Pokémon Showdown server — combining **computer vision (CNN)**, a **Pokédex vector database**, a **from-scratch Knowledge Graph**, and **Deep RL + Game Theory**.

## What This Is

pokegym2 is the successor to [pokegym](https://github.com/Hrishirt/pokegym) — a project that trained a PPO agent to beat Gym Leader Brock in FireRed by reading raw GBA memory. pokegym2 moves to full 6v6 competitive Pokémon (Gen 9 18-type mechanics) and models **how a human actually plays**:

1. **See** the opponent's Pokémon visually (instead of peeking at hidden server memory).
2. **Recognize** it by matching its visual embedding against a database of all ~1,025 Pokémon.
3. **Reason** using a Knowledge Graph of types, moves, matchups, and common threats to trace what works, what is immune, and which bench Pokémon can safely switch in.
4. **Decide** under uncertainty (hidden opponent moves/items/bench — a POMDP / imperfect-information game) using Deep RL and game-theoretic decision making (moving from pure maximin toward mixed-strategy Nash policies via self-play).

## Architecture (In Progress)

```
Battle Screen / Sprite Crop (pixels)
        │
        ▼
[1. Perception: PyTorch CNN]
  Maps cropped sprite → embedding vector z ∈ R^d
        │
        ▼
[2. Recognition: Sprite / Pokédex DB]
  Matches z via cosine similarity against all ~1,025 Pokémon
  → Identifies species + static info (base stats, sprite ref)
        │
        ▼
[3. Memory & Reasoning: Knowledge Graph (from scratch)]
  Directed, weighted, labeled graph G = (V, E) + Matrix Engine
  • Nodes: Pokemon, Type, Move (and later Abilities / Common Moves)
  • Edges: HAS_TYPE, MOVE_TYPE, EFFECTIVE (0x, 0.5x, 2x), COMMON_MOVE
  • Traces move effectiveness, STAB, immunities, bench switch-in safety,
    and belief distributions over hidden opponent moves
        │
        ▼
[4. Decision Policy: Deep RL + Game Theory]
  POMDP observation = KG-traced matchup features + HP / status / belief state
  • From-scratch PyTorch DQN → Actor-Critic → PPO (with action masking)
  • Self-play toward unexploitable mixed-strategy Nash policies
        │
        ▼
Move / Switch Selection → Local Showdown Server (poke-env)
```

## Why This Design?

- **Human-like separation of concerns (Neuro-Symbolic AI):** Humans don't play 50,000 games to rediscover that Fire beats Grass. Static world rules live in the **Knowledge Graph**; sequential multi-turn strategy (setup moves, status, switching, sacrificing, bluffing) is learned by **RL**.
- **Fast headless training + visual inference (Sim-to-Real decoupling):** Training RL off live browser screenshots is bottlenecked by turn animations. By training the CNN independently on augmented sprites and feeding headless Showdown states through the same `Vision → DB → Knowledge Graph` interface during RL training, training stays fast while keeping the exact same pipeline for live `mss` screen-capture play.
- **Game theory under imperfect information:** Competitive Pokémon is a simultaneous-move, 2-player zero-sum **POMDP**. Pure maximin ($\max_a \min_b Q(s, a, b)$) gives safe worst-case play, while stochastic RL policies trained with self-play learn mixed strategies ($\max_\pi \min_\sigma \mathbb{E}[Q(s, a, b)]$) that resist opponent reads.

## Engineering & Math Roadmap

| Phase | Module | What Gets Built | Core Math & CS Concepts |
| :--- | :--- | :--- | :--- |
| **1** | **Knowledge Graph (`kg/`)** | From-scratch directed weighted graph (`Node`, `Edge`, `KnowledgeGraph` adjacency list) + NumPy Matrix Engine + Gen 9 18-type data (scaling to all ~1,025 Pokémon) + greedy KG-only baseline bot | Graph theory $G=(V,E)$, adjacency lists vs. matrices, multi-hop traversal, linear algebra ($\mathbf{M}_{\log} = \mathbf{P}\mathbf{L}^\top$, immunity mask $\mathbf{P}\mathbf{Z}^\top > 0$) |
| **2** | **Vision & DB Matcher (`vision/`)** | From-scratch PyTorch CNN trained on augmented Pokémon sprites + vector DB lookup across all Pokémon | 2D convolutions, receptive fields, backprop & chain rule, metric learning (Triplet / Contrastive loss), $L_2$ norms & cosine similarity |
| **3** | **RL Environment & Policies (`env/`, `agent/`)** | Custom Gymnasium wrapper around `poke-env` fed strictly through `Vision → DB → KG`, from-scratch PyTorch DQN → PPO with action masking, reward-shaping ablations (raw win/HP vs. immunity penalties vs. effectiveness shaping) | MDPs & POMDPs, Bellman equations, TD error, policy gradients (log-derivative trick), GAE, PPO clipped objective, reward hacking & shaping |
| **4** | **Game Theory & Live Play** | Opponent move-belief tracking via KG (`COMMON_MOVE` priors + Bayesian updates), maximin baseline, PPO self-play + Elo tracking, and live `mss` screen-capture mode | Zero-sum games, Minimax / Maximin, Mixed-Strategy Nash Equilibrium, Bayesian belief updates, Elo / Bradley-Terry ratings |

## Current Status

- [x] Local Showdown server running
- [x] Two random agents battling each other via `poke-env`
- [x] Gen 9 18-type chart, starter roster, and moves dataset (`kg/data.py`)
- [ ] **In progress:** From-scratch Knowledge Graph (`kg/graph.py` — `Node`, `Edge`, `KnowledgeGraph` core done; next: `get_edges`, `get_effectiveness`, data loader & tests)
- [ ] Vectorized Matrix Engine (`kg/matrix_engine.py`) + property tests (`Graph == Matrix`)
- [ ] Scale KG ingestion to all ~1,025 Pokémon (`poke-env` / Showdown Pokédex)
- [ ] CNN sprite encoder + vector DB matcher
- [ ] Custom Gymnasium environment wrapping `poke-env` via `Vision → DB → KG`
- [ ] From-scratch PyTorch DQN / PPO training loop + reward-shaping ablations
- [ ] Maximin / self-play benchmarking & live `mss` screen-capture mode

## Stack

- Python 3.11
- [poke-env](https://github.com/hsahovic/poke-env) — Pokémon Showdown Python interface
- [Pokémon Showdown](https://github.com/smogon/pokemon-showdown) — local battle server
- NumPy — vectorized Knowledge Graph matrix engine
- PyTorch — from-scratch CNN encoder, metric learning, and DQN/PPO policies
- Gymnasium — RL environment interface
- mss — screen capture for live visual mode

## Setup

### Prerequisites
- Python 3.10+
- Node.js (for local Showdown server)

### 1. Start the local Showdown server

```bash
git clone https://github.com/smogon/pokemon-showdown.git
cd pokemon-showdown
npm install
node pokemon-showdown start --no-security
```

Server runs on `localhost:8000`.

### 2. Install Python dependencies

```bash
pip install poke-env stable-baselines3 torch gymnasium numpy
```

### 3. Test the connection

```bash
python test_connection.py
# Player created successfully
# Username: RandomPlayer 1
```

### 4. Run a test battle

```bash
python test_battle.py
# Two random agents fight on your local server
# Result prints to terminal
```

## Project Structure

```
pokegym2/
├── kg/
│   ├── data.py           # Gen 9 18-type chart, starter Pokémon & moves
│   ├── graph.py          # From-scratch directed weighted Knowledge Graph (in progress)
│   └── matrix_engine.py  # Vectorized NumPy matchup engine P @ L.T (coming)
├── vision/               # CNN sprite encoder + vector DB matcher (coming)
├── env/
│   └── showdown_env.py   # Custom Gymnasium environment via Vision → DB → KG (coming)
├── agent/
│   └── rl_agent.py       # From-scratch PyTorch DQN/PPO + self-play (coming)
├── tests/                # Unit & property tests (Graph == Matrix) (coming)
├── test_connection.py    # Verify poke-env connects to local server
├── test_battle.py        # Two random agents fight each other
└── README.md
```

## Related Projects

**pokegym** — the predecessor to this project. A PPO agent that beats Gym Leader Brock in Pokémon FireRed by reading encrypted GBA RAM directly via a Lua TCP socket bridge. No type chart, no hardcoded rules — the agent discovers Water Gun beats Rock types through reward shaping alone.

→ [github.com/Hrishirt/pokegym](https://github.com/Hrishirt/pokegym)

## Citation

This project uses `poke-env` for interfacing with Pokémon Showdown:

```
@misc{poke_env,
    author       = {Haris Sahovic},
    title        = {Poke-env: pokemon AI in python},
    url          = {https://github.com/hsahovic/poke-env}
}
```

The local battle server is powered by the open-source [Pokémon Showdown](https://github.com/smogon/pokemon-showdown) project maintained by Smogon.
