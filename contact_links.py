"""Public portfolio destinations used by the static site generator."""
from html import escape

EMAIL = "vedantgharat37@gmail.com"
MAILTO = f"mailto:{EMAIL}"
SOCIAL_LINKS = (
    ("GitHub", "https://github.com/iykyk-vedant"),
    ("LinkedIn", "https://www.linkedin.com/in/vedant-gharat-b80390258/"),
    ("X", "https://x.com/VedantGharat13"),
    ("Instagram", "https://www.instagram.com/Thevedantgharat/"),
    ("Discord", "https://discord.com/users/913291023751462972"),
    ("Telegram", "https://t.me/edo_tensei_madara"),
)

GERRIT = "https://gerrit.wikimedia.org/r/dashboard/iyiyk-vedant"
MEDIAWIKI = "https://www.mediawiki.org/w/index.php?title=User:Iyiyk-vedant"
WIKIMEDIA_LINKS = (("Gerrit", GERRIT), ("MediaWiki", MEDIAWIKI))

def render_contact_links(links=SOCIAL_LINKS, css_class=None):
    attr = f' class="{escape(css_class)}"' if css_class else ""
    return "".join(
        f'<a{attr} href="{escape(url)}">{escape(label)}</a>'
        for label, url in links
    )
