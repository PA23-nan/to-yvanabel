# To Yvanabel, With Love ♡

A purple Christmas keepsake from Paul, built with Python, HTML, CSS, and JavaScript.

**Public gift URL:** https://a-lavender-christmas-letter.alpinealbatross64.chatgpt.site

## Run on your Mac with VS Code

1. Unzip the project and open the folder in VS Code.
2. Open the integrated terminal and run:

   ```bash
   python3 app.py
   ```

3. Visit http://localhost:8000 in your browser.
4. Press Ctrl+C in the terminal when you are finished.

Python 3.10 or newer is recommended. No pip packages are required.

## Customize

- `app.py`: the recipient, sender, full letter, and hidden poem. Python creates the page and checks that the acrostic spells the recipient’s name.
- `assets/template.html`: page layout.
- `assets/style.css`: the lavender styling and animations.
- `assets/script.js`: envelope, name reveal, falling hearts, and replay.
- `assets/christmas-keepsake.png`: the approved printable Christmas card.

## Build a public-ready copy

Run `python3 app.py --build`. Upload the resulting `dist/` folder to a static web host.
This public URL is already hosted and shows the same gift experience, but the hosted site uses static HTML/CSS/JavaScript rather than a live Python server. Changes to your local Python project will not automatically change the public URL.

The local server is intended only for development and is bound to localhost. Do not expose it directly to the internet.
