def fig(src,alt,cap=None,cls=""):
    c=f'<figcaption class="cap">{cap}</figcaption>' if cap else ""
    return f'<figure class="fig {cls}"><img src="{src}" alt="{alt}">{c}</figure>'
