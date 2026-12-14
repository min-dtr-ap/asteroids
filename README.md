# Asteroids

A pygame take on Asteroids. Fly a ship through a wrapping starfield, shoot spinning asteroids, and pick up powerups as the waves get harder.

Requires Python 3.13. Dependencies are pinned in `pyproject.toml` and installed with [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run python main.py
```

## Controls

| Action | Input |
| --- | --- |
| Turn | `A` / `D` |
| Thrust / reverse | `W` / `S` |
| Aim | Move the mouse. `A` or `D` switches back to keyboard turning. |
| Shoot | `Space` or left click |
| Drop a bomb | `E` or right click |
| Pause | `Esc`, or click away from the window |

The ship drifts. Thrust accelerates it, and it keeps moving when you let go.

While paused, choose Resume, Restart, or Quit with `W` / `S` or the arrow keys and `Enter`, or click an option. `Esc` resumes.

On the game over screen, `R` or `Enter` starts another round and `Esc` quits. The best score lasts for the session.

## Playing

You start with 3 lives and one bomb. Destroying an asteroid scores points, with smaller ones worth more. A destroyed asteroid sometimes drops a powerup. Collecting a kind you have already maxed out adds bonus points instead.

Asteroids bounce off each other and come in three materials:

- **Rock** is the common asteroid and splits in two.
- **Iron** shows up from level 3. It is tougher, heavier, and worth more.
- **Crystal** shows up from level 4. It splits into three.

Larger sizes unlock as the level rises. Ramming an asteroid damages it. If you still have a shield, the hit spends one shield layer and knocks you clear. Otherwise you lose a life. Speed, fire rate, multishot, and damage reset on death. Bombs stay. After the last life, the explosion plays out, then the game over screen appears.

The HUD lists each upgrade. Levels advance with time and score. Spawn rate, asteroid speed, and the number of asteroids on screen all rise with the level.
