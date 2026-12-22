"""Sphinx configuration for the pynetmeta documentation."""

project = "pynetmeta"
author = "YOUR_NAME"
copyright = "2026, YOUR_NAME"

extensions = [
    "myst_nb",
    "sphinx_copybutton",
]

myst_enable_extensions = [
    "amsmath",
    "colon_fence",
    "deflist",
    "dollarmath",
]
myst_heading_anchors = 3

nb_execution_mode = "off"

exclude_patterns = ["_build", "jupyter_execute", "Thumbs.db", ".DS_Store"]

html_theme = "pydata_sphinx_theme"
html_title = "pynetmeta"
html_theme_options = {
    "github_url": "https://github.com/YOUR_GITHUB_USER/pynetmeta",
    "navigation_with_keys": False,
}
