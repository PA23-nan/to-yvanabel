"""To Yvanabel, With Love — a Python-powered Christmas keepsake.

Run: python3 app.py
Export static files: python3 app.py --build
No external packages required.
"""
from argparse import ArgumentParser
from functools import partial
from html import escape
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from shutil import copy2

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
OUTPUT = ROOT / "dist"

RECIPIENT = "Yvanabel"
SENDER = "Paul"
LIVE_URL = "https://a-lavender-christmas-letter.alpinealbatross64.chatgpt.site"

LOVE_LETTER = [
    """From the moment our paths crossed, something just felt different.
A kind of peace, a spark, a connection that words can’t fully explain,
but my heart knew it was real.""",
    """You bring out a side of me that’s happier, calmer, and more myself.
In your presence, even the simplest moments feel special — your laughter, your energy, and the way you just get me.""",
    """I love how we can be serious about our faith, while also being playful, goofy, and completely ourselves.
You challenge me, support me, and inspire me to be a better man — in my walk with God, in my goals, and in life overall.""",
    """You’re thoughtful, genuine, and full of so much love.
The way you care, the way you listen, and the way you show up for me reminds me every day how blessed I am to have you.""",
    """As we grow together, I’m excited for all that’s ahead — more memories, deeper love, and a future built on faith, trust, and the bond we share.""",
    """No Christmas lights could ever compare
to the happiness I feel whenever you’re there.
And if I had one Christmas wish come true,
it would be to share many more with you.""",
]

HIDDEN_POEM = [
    "You are the sweetest part of my days.",
    "Valuing your heart in countless ways.",
    "A blessing I never knew I needed.",
    "Never have my prayers felt so beautifully answered.",
    "All the little moments mean the world to me.",
    "Beside you is where I love to be.",
    "Every day, our connection grows anew.",
    "Life feels a little more beautiful with you.",
]


def render_page() -> str:
    """Create HTML from the letter, sender, recipient, and acrostic."""
    hidden_name = "".join(line[0] for line in HIDDEN_POEM)
    if hidden_name.casefold() != RECIPIENT.casefold():
        raise ValueError("The first letters of the hidden poem must spell the recipient's name.")

    letter_html = "\n".join(
        "<p>" + "<br>".join(escape(line) for line in stanza.splitlines()) + "</p>"
        for stanza in LOVE_LETTER
    )
    poem_html = "\n".join(
        f'<li style="--i:{index}"><span><span class="initial">{escape(line[0])}</span>{escape(line[1:])}</span></li>'
        for index, line in enumerate(HIDDEN_POEM)
    )
    template = (ASSETS / "template.html").read_text(encoding="utf-8")
    substitutions = {
        "RECIPIENT": escape(RECIPIENT),
        "SENDER": escape(SENDER),
        "LOVE_LETTER": letter_html,
        "HIDDEN_POEM": poem_html,
        "HIDDEN_NAME": escape(hidden_name),
    }
    for key, value in substitutions.items():
        template = template.replace("{{" + key + "}}", value)
    return template


def build(output: Path = OUTPUT) -> Path:
    """Export an independently hostable HTML/CSS/JS website."""
    output.mkdir(parents=True, exist_ok=True)
    (output / "index.html").write_text(render_page(), encoding="utf-8")
    for name in ("style.css", "script.js", "christmas-keepsake.png"):
        copy2(ASSETS / name, output / name)
    return output


def serve(port: int) -> None:
    """Run the built website on your computer."""
    directory = build()
    handler = partial(SimpleHTTPRequestHandler, directory=str(directory))
    with ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
        print(f"Your Christmas site: http://localhost:{server.server_port}")
        print(f"Public keepsake link: {LIVE_URL}")
        print("Press Ctrl+C to stop.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nMerry Christmas!")


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="Export the website without starting a server")
    parser.add_argument("--port", type=int, default=8000, help="Local port (default: 8000)")
    args = parser.parse_args()
    if args.build:
        print(f"Website built in: {build()}")
    else:
        serve(args.port)


if __name__ == "__main__":
    main()
