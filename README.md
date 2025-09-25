OSRS Woodcutting Bot (Educational)

DISCLAIMER: This project is for educational and research purposes only. Using bots may violate the game Terms of Service and can lead to bans. Use at your own risk and preferably only in private servers or sandbox environments.

Features (planned)
- Dry-run mode (no clicks/inputs)
- Computer vision detection via templates
- Simple state machine: find tree -> click -> wait -> drop logs
- Humanized delays and randomized paths

Quick start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m osrs_bot --help
```

Structure
```
osrs_bot/
  __init__.py
  cli.py
  config.py
  input_controller.py
  state_machine.py
  vision.py
  detectors/
    __init__.py
    trees.py
```

Ethics & Terms
- Do not use this to gain unfair advantage in online games.
- Do not run this in the official OSRS client or servers.

