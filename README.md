# 🧩 BasicMazeGame — A Top-Down Maze Adventure


**Navigate the maze. Beat the clock. Earn all three stars!** ⭐

BasicMazeGame is a top-down maze game built around exploration, quick decision-making, and time-based challenges. With 50 levels of increasing difficulty, a star-based performance system, and customizable audio settings, the game challenges players to find their way through increasingly tricky mazes while racing against the clock.

The goal is simple: reach the finish, complete each maze as quickly as possible, and earn the highest rating you can.

## ✨ Features

- 🧩 **50 Maze Levels** — Progress through 50 levels designed to become more challenging as you advance.
- ⏱️ **Timed Gameplay** — Complete each maze while racing against the clock.
- ⭐ **Three-Star Rating System** — Earn three, two, or one star based on your completion time.
- 🗺️ **Level Selection Menu** — Choose levels from the Play menu and view your star ratings.
- 🏠 **Main Menu** — Access Play, Settings, and Quit options.
- 🔊 **Customizable Audio** — Adjust level sound effects and background music independently.
- 📈 **Progression-Based Difficulty** — Take on more demanding maze layouts as you progress.
- 🎮 **Top-Down Gameplay** — Navigate the maze from a top-down perspective.

## 🎮 How to Play

## Launch the game and open the main menu.
## Select **Play** to access the level selection screen.
## Choose a maze level.
## Navigate through the maze and find the exit.
## Complete the level before time runs out or as quickly as possible, according to the game's rules.
## Earn stars based on your completion time.
## Continue through the 50 levels and improve your performance.

## ⭐ The Star Rating System

Each level evaluates your completion time and awards a performance rating.

| Rating | Meaning |
|---|---|
| ⭐⭐⭐ Three stars | Fastest completion time |
| ⭐⭐ Two stars | Good completion time |
| ⭐ One star | Level completed, but with a slower time |

The exact time thresholds depend on the game's level configuration.

Your earned stars are displayed in the level selection menu, allowing you to review your performance and revisit levels to improve your score.

## ⚙️ Settings

The Settings menu lets players customize the game's audio experience.

- **Level Sound:** Adjust the volume of in-game sound effects.
- **Music Sound:** Adjust the background music volume.

The separate controls allow players to balance gameplay sounds and music according to their preferences.

## 🛠️ Technology Stack

The repository uses a modular structure with Python entry-point and configuration files.

- **Programming Language:** Python
- **Game Logic:** `main.py`
- **Game Configuration:** `constants.py`
- **Assets:** Images and other visual resources
- **Level Data:** Resources stored in the `data/` directory
- **UI Organization:** Dedicated screens and utility modules

The exact graphics framework and external dependencies should be confirmed from the source code.

## 📁 Project Structure

```text
BasicMazeGame/
│
├── assets/
│   └── images/       # Visual assets
│
├── data/             # Game and level data
├── screens/          # Menu, settings, and game screens
├── utils/            # Shared utility functions
│
├── constants.py      # Configuration and constants
├── main.py           # Main application entry point
├── **README**.md         # Project documentation
└── .gitattributes
```

## 🚀 Getting Started

### Prerequisites

- Python installed on your system
- pip package manager
- Required dependencies for the game

### 1. Clone the repository

```bash
git clone [https://github.com/**YASHRAWAT**-**1611**/BasicMazeGame.git](https://github.com/**YASHRAWAT**-**1611**/BasicMazeGame.git)
```

### 2. Navigate to the project directory

```bash
cd BasicMazeGame
```

### 3. Install dependencies

If the repository includes a `requirements.txt` file, install the dependencies with:

```bash
pip install -r requirements.txt
```

Otherwise, install the packages required by the game's imports.

### 4. Run the game

```bash
python main.py
```

## 🎯 Game Design Goals

BasicMazeGame focuses on three core ideas:

**1. Progressive difficulty**

Each new level aims to provide a more challenging maze experience than the previous one.

**2. Time-based replayability**

The timer encourages players to find more efficient routes and replay levels to improve their performance.

**3. Player customization**

The level selection screen and independent audio controls make the game easier to navigate and personalize.

## 🔮 Future Improvements

Potential enhancements include:

- Save and resume overall campaign progress.
- Add new maze themes and environments.
- Introduce obstacles, traps, and moving hazards.
- Add leaderboards for fastest completion times.
- Provide level-specific best-time records.
- Add achievements for completing milestones.
- Include additional sound effects and visual feedback.
- Introduce procedurally generated maze variations.

## 🎓 What I Learned

This project explores practical game-development concepts, including:

- Game loops and player movement
- Maze navigation and collision handling
- Level progression and difficulty balancing
- Timers and performance evaluation
- Star-based scoring systems
- Menu and settings design
- Audio configuration
- Modular application architecture

## 👨‍💻 Developer

**Yash Rawat**

- GitHub: [@**YASHRAWAT**-**1611**](https://github.com/**YASHRAWAT**-**1611**)
- LinkedIn: [Yash Rawat](https://[www.linkedin.com/in/yash-rawat-2a426a265](https://www.linkedin.com/in/yash-rawat-2a426a265))

---

**Find the path. Beat the timer. Master all 50 mazes.** 🧩⭐

## 📄 License

Add an appropriate open-source license if you intend to permit others to use, modify, or distribute the project.
