"""The site bar's links and a page's breadcrumb, for the pages of this repository.

Pages are named by their site paths (map/places/x.html). The links come from the site's frame (frame.py); a page of the
map marks Map. The breadcrumb leads from the map: Map › the steps given › the page.
"""
from html import escape
import posixpath

from frame import shell

SECTIONS = [tuple(s) for s in shell()['sections']]


def site_navigation(source, cls='site-nav'):
    """The bar's links for the page at site path `source`, with Map marked."""
    root = '../' * source.count('/')
    nav = shell()['nav'].replace('{root}', root)
    nav = nav.replace(f'<a href="{root}map/index.html">', f'<a href="{root}map/index.html" aria-current="location">', 1)
    return nav.replace('class="primary-nav editorial-nav"', f'class="primary-nav {escape(cls, quote=True)}"')


def site_crumbs(source, title, middle=()):
    """Map › any steps given as (site path, label) › the page."""
    rel = lambda target: posixpath.relpath(target, posixpath.dirname(source) or '.')
    items = [(rel('map/index.html'), 'Map')] + [(rel(path), label) for path, label in middle]
    links = ''.join(f'<li><a href="{escape(h, quote=True)}">{escape(label)}</a></li>' for h, label in items)
    return f'<nav class="breadcrumbs site-crumbs" aria-label="Breadcrumb"><ol>{links}<li><span aria-current="page">{escape(title)}</span></li></ol></nav>'
