"""Public portfolio destinations used by the static site generator."""
from html import escape
from social_icons import ICON_PATHS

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

def social_icon(label):
    path = ICON_PATHS[label]
    return f'<svg class="social-icon" viewBox="0 0 24 24" width="18" height="18" fill="currentColor" fill-rule="evenodd" aria-hidden="true" focusable="false"><path d="{path}"/></svg>'

def render_contact_links(links=SOCIAL_LINKS, css_class=None, *, icons=False):
    attr = f' class="{escape(css_class)}"' if css_class else ""
    result = []
    for label, url in links:
        plain = escape(label)
        body = f'<span class="social-icon-label">{social_icon(label)}<span>{plain}</span></span>' if icons else plain
        result.append(f'<a{attr} href="{escape(url)}" aria-label="{plain}">{body}</a>')
    return "".join(result)
