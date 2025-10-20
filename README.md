1) Prepare your laptop (install Python & packages)
Windows

Install Python:

Download & install from https://www.python.org/downloads
 (choose latest 3.x).

Important: during install tick “Add Python to PATH”.

Open Command Prompt (Press Win → type cmd → Enter).

macOS / Linux

macOS: Python 3 may already be installed. If not, install via Homebrew:

/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install python


Linux (Ubuntu/Debian):

sudo apt update
sudo apt install python3 python3-pip


Open Terminal.

2) (Recommended) Create a project folder and virtual environment

In terminal / cmd:

# Create project folder on Desktop
cd %USERPROFILE%\Desktop        # Windows
# or cd ~/Desktop                # macOS / Linux
mkdir ChessAI_Miniproject
cd ChessAI_Miniproject

# Create virtual env (optional but recommended)
python -m venv venv

# Activate virtual env:
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate


If python doesn't work, try python3.

3) Install required library

With virtual env active (or system-wide if you skipped venv):

pip install python-chess


(If pip command fails use python -m pip install python-chess or python3 -m pip install python-chess.)

4)It uses UCI move input, e.g., e2e4, g1f3, e7e5.

search_depth = 2 means AI looks 2 plies (AI move + opponent reply). Increase to 3 or 4 to improve strength but it will take more time.

This is text/console based (no GUI). It’s simple to run and easy to include screenshots of console output.

5) Run the code

In terminal (inside ChessAI_Miniproject and with venv active if used):

python main.py


If python fails try python3 main.py.

You should see:

Simple Chess AI (Minimax, depth-limited).
Search depth = 2
Starting game. You play White. Enter moves in UCI format (e2e4).
r n b q k b n r
p p p p p p p p
. . . . . . . .
...
Your move (or 'quit'):


Type a move like e2e4 and press Enter. AI will think and respond, showing its move and evaluation time.

6) Change the search depth (make AI stronger or faster)

Open main.py and change:

search_depth = 2


to

search_depth = 3   # stronger but slower
# or 4 (much slower for a naive minimax)


Save and run again.
