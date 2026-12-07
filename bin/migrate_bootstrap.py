#!/usr/bin/env python3
"""Rewrite Bootstrap CSS class names in templates, JavaScript, CSS and Python files.

This is a helper for migrating the frontend from one Bootstrap major version
to the next. It only performs mechanical 1:1 (or 1:n) renames of class names.
Component changes which require changes to the DOM structure have to be done
manually.

Class names are only replaced where they are used as class names:

* inside `class="…"` attributes (also in HTML snippets inside JavaScript),
  where Jinja expressions inside the attribute value are handled as well,
* inside string literals of Jinja keyword arguments or variables whose name
  contains `class` (e.g. `aclass="btn btn-default"`),
* inside arguments of jQuery's `addClass`, `removeClass`, `toggleClass` and
  `hasClass` and inside CSS selectors (in `.css` files and in selector strings
  of `$(…)`, `.find(…)` and similar functions),
* additionally, class names containing a hyphen (like `pull-right`) are
  distinctive enough that they are replaced in every string literal
  consisting solely of class-like tokens, e.g. in Python code.

Usage:

    bin/migrate_bootstrap.py --to 4 [--category CATEGORY ...] [--dry-run]
    bin/migrate_bootstrap.py --to 4 --report
    bin/migrate_bootstrap.py --to 5-cleanup

With `--report`, all class names found in class contexts are listed together
with the information whether they are known to the target Bootstrap version
or the project's own stylesheet.
"""

import argparse
import collections
import pathlib
import re
import sys
from collections.abc import Callable, Iterator

REPO = pathlib.Path(__file__).resolve().parent.parent

#: Files (relative to the repository root) which are processed.
FILE_GLOBS = (
    "cdedb/frontend/templates/web/**/*.tmpl",
    "cdedb/frontend/**/*.py",
    "cdedb/models/**/*.py",
    "cdedb/database/constants.py",
    "static/*.js",
    "static/*.css",
)

# A mapping value is the whitespace separated list of replacement classes.
# An empty string means that the class is simply dropped.
Mapping = dict[str, str]

# ##################### #
# Bootstrap 3 -> 4      #
# ##################### #

_BS4_GRID = {}
for _n in range(1, 13):
    _BS4_GRID[f"col-xs-{_n}"] = f"col-{_n}"
for _n in range(0, 12):
    _BS4_GRID[f"col-xs-offset-{_n}"] = f"offset-{_n}"
    for _bp in ("sm", "md", "lg"):
        _BS4_GRID[f"col-{_bp}-offset-{_n}"] = f"offset-{_bp}-{_n}"

BS3_TO_BS4: dict[str, Mapping] = {
    # Grid: `xs` is the implicit default breakpoint, offsets got their own classes.
    "grid": _BS4_GRID,
    # Utility classes which have a direct equivalent.
    "utilities": {
        "pull-right": "float-right",
        "pull-left": "float-left",
        "center-block": "d-block mx-auto",
        "hidden": "d-none",
        "hide": "d-none",
        "hidden-print": "d-print-none",
        "visible-print": "d-none d-print-block",
        "visible-print-block": "d-none d-print-block",
        "visible-print-inline": "d-none d-print-inline",
        "visible-print-inline-block": "d-none d-print-inline-block",
        "img-responsive": "img-fluid",
        "img-rounded": "rounded",
        "img-circle": "rounded-circle",
        "text-justify": "text-justify",
        # BS3 contextual backgrounds were subtle, BS4 ones are saturated.
        # We provide the BS 5.3 `-subtle` variants in our Bootstrap build.
        "bg-success": "bg-success-subtle",
        "bg-info": "bg-info-subtle",
        "bg-warning": "bg-warning-subtle",
        "bg-danger": "bg-danger-subtle",
    },
    # Collapse, modal and tab states.
    "states": {
        "in": "show",
    },
    "buttons": {
        "btn-default": "btn-light",
        "btn-group-justified": "d-flex",
    },
    "forms": {
        "input-sm": "form-control-sm",
        "input-lg": "form-control-lg",
        "form-control-static": "form-control-plaintext",
        "control-label": "col-form-label",
        "help-block": "form-text",
    },
    "tables": {
        "table-condensed": "table-sm",
    },
    "labels": {
        "label": "badge",
        "label-default": "badge-secondary",
        "label-primary": "badge-primary",
        "label-success": "badge-success",
        "label-info": "badge-info",
        "label-warning": "badge-warning",
        "label-danger": "badge-danger",
    },
    "panels": {
        "panel": "card",
        "panel-heading": "card-header",
        "panel-title": "card-title",
        "panel-body": "card-body",
        "panel-footer": "card-footer",
        "panel-default": "",
        # Bootstrap 4 has no contextual cards. We provide these classes ourselves
        # to keep the subtle look of the Bootstrap 3 panels.
        "panel-primary": "card-primary",
        "panel-success": "card-success",
        "panel-info": "card-info",
        "panel-warning": "card-warning",
        "panel-danger": "card-danger",
    },
    # Classes without any effect in Bootstrap 4. Only to be applied after the
    # manual migration steps, which may need these classes as markers.
    "drop": {
        "form-horizontal": "",
        "checkbox": "",
        "radio": "",
        "navbar-default": "navbar-light",
    },
}

# ##################### #
# Bootstrap 4 -> 5      #
# ##################### #

_BS5_DIRECTIONAL = {}
for _bp in ("", "-sm", "-md", "-lg", "-xl"):
    _BS5_DIRECTIONAL[f"float{_bp}-left"] = f"float{_bp}-start"
    _BS5_DIRECTIONAL[f"float{_bp}-right"] = f"float{_bp}-end"
    _BS5_DIRECTIONAL[f"text{_bp}-left"] = f"text{_bp}-start"
    _BS5_DIRECTIONAL[f"text{_bp}-right"] = f"text{_bp}-end"
    for _size in ("0", "1", "2", "3", "4", "5", "auto"):
        _BS5_DIRECTIONAL[f"ml{_bp}-{_size}"] = f"ms{_bp}-{_size}"
        _BS5_DIRECTIONAL[f"mr{_bp}-{_size}"] = f"me{_bp}-{_size}"
        _BS5_DIRECTIONAL[f"pl{_bp}-{_size}"] = f"ps{_bp}-{_size}"
        _BS5_DIRECTIONAL[f"pr{_bp}-{_size}"] = f"pe{_bp}-{_size}"
    for _size in ("1", "2", "3", "4", "5"):
        _BS5_DIRECTIONAL[f"ml{_bp}-n{_size}"] = f"ms{_bp}-n{_size}"
        _BS5_DIRECTIONAL[f"mr{_bp}-n{_size}"] = f"me{_bp}-n{_size}"

BS4_TO_BS5: dict[str, Mapping] = {
    "utilities": {
        **_BS5_DIRECTIONAL,
        "sr-only": "visually-hidden",
        "sr-only-focusable": "visually-hidden-focusable",
        "font-weight-bold": "fw-bold",
        "font-weight-normal": "fw-normal",
        "font-weight-light": "fw-light",
        "font-italic": "fst-italic",
        "text-monospace": "font-monospace",
        "rounded-left": "rounded-start",
        "rounded-right": "rounded-end",
        "border-left": "border-start",
        "border-right": "border-end",
        "border-left-0": "border-start-0",
        "border-right-0": "border-end-0",
        "no-gutters": "g-0",
        "embed-responsive": "ratio",
        "text-hide": "",
    },
    "badges": {
        "badge-pill": "rounded-pill",
        "badge-primary": "text-bg-primary",
        "badge-secondary": "text-bg-secondary",
        "badge-success": "text-bg-success",
        "badge-info": "text-bg-info",
        "badge-warning": "text-bg-warning",
        "badge-danger": "text-bg-danger",
        "badge-light": "text-bg-light",
        "badge-dark": "text-bg-dark",
    },
    "forms": {
        "custom-select": "form-select",
        "custom-select-sm": "form-select-sm",
        "custom-select-lg": "form-select-lg",
        "custom-range": "form-range",
        "custom-control": "form-check",
        "custom-control-input": "form-check-input",
        "custom-control-label": "form-check-label",
        "custom-switch": "form-switch",
        "form-row": "row g-2",
        # `.form-group` was removed, but we keep it as a project class
        # (styled in `_components5.scss`), since our scripts rely on it.
        # `.input-group-prepend`/`-append` were removed as well,
        # but their content must be unwrapped, which is done manually.
    },
    "colors": {
        # BS5.3 derives the plain text colors from the saturated brand colors,
        # the emphasis variants correspond to the text colors of BS3.
        "text-success": "text-success-emphasis",
        "text-info": "text-info-emphasis",
        "text-warning": "text-warning-emphasis",
        "text-danger": "text-danger-emphasis",
    },
    "drop": {
        "media": "d-flex",
        "media-body": "flex-grow-1",
    },
}

###########################
# Project classes -> BS5  #
###########################

# Our own helper classes which have an equivalent utility in Bootstrap 5.
# Use `--to 5-cleanup` after the migration to Bootstrap 5.
BS5_CLEANUP: dict[str, Mapping] = {
    "utilities": {
        "nowrap": "text-nowrap",
        "text-italic": "fst-italic",
        "strikethrough": "text-decoration-line-through",
        "dummy": "invisible",
        "table-slim": "w-auto",
        "text-right-responsive": "text-center text-md-end",
    },
}

MAPPINGS = {"4": BS3_TO_BS4, "5": BS4_TO_BS5, "5-cleanup": BS5_CLEANUP}

#: Tokens which are too generic to be replaced outside of explicit class contexts.
AMBIGUOUS = {
    "hidden",
    "hide",
    "show",
    "in",
    "label",
    "badge",
    "panel",
    "checkbox",
    "radio",
    "media",
    "close",
    "active",
    "disabled",
    "open",
    "small",
    "pager",
    "well",
}

_TOKEN = r"[A-Za-z_][\w-]*"
_CLASSLIST = re.compile(rf"\s*(?:{_TOKEN}\s+)*(?:{_TOKEN})?")
_STRING = re.compile(r"""(?P<q>["'])(?P<s>(?:\\.|(?!(?P=q)).)*)(?P=q)""", re.DOTALL)


class Migrator:
    def __init__(self, mapping: Mapping) -> None:
        self.mapping = mapping
        self.stats: collections.Counter[str] = collections.Counter()
        self.seen: dict[str, set[str]] = collections.defaultdict(set)
        self.current_file = ""

    # -- basic token replacement ------------------------------------------- #
    def replace_tokens(
        self, value: str, allow_ambiguous: bool = True, record: bool = True
    ) -> str:
        """Replace class tokens in a whitespace separated class list.

        Parts of the value which are not class-like (e.g. Jinja placeholders
        as `%s`) are left untouched.
        """

        def repl(m: re.Match[str]) -> str:
            tok = m.group(0)
            if record:
                self.seen[tok].add(self.current_file)
            if tok in self.mapping and (allow_ambiguous or tok not in AMBIGUOUS):
                self.stats[tok] += 1
                return self.mapping[tok]
            return tok

        ret = re.sub(rf"(?<![\w.#$-]){_TOKEN}(?![\w-])", repl, value)
        if ret != value:
            # Collapse duplicate whitespace which results from dropped classes,
            # but preserve leading and trailing whitespace and line breaks.
            ret = re.sub(r"(?<=\S)[ ]{2,}(?=\S)", " ", ret)
            lead = re.match(r"\s*", value).group(0)  # type: ignore[union-attr]
            trail = re.search(r"\s*$", value).group(0)  # type: ignore[union-attr]
            if not ret.strip():
                return ret.strip()
            ret = lead + ret.strip(" ") + trail if lead or trail else ret.strip(" ")
        return ret

    def replace_in_strings(
        self, code: str, allow_ambiguous: bool, only_classlike: bool = False
    ) -> str:
        """Replace class tokens in all string literals of a code fragment."""

        def repl(m: re.Match[str]) -> str:
            s = m.group("s")
            if only_classlike and not _CLASSLIST.fullmatch(s):
                return m.group(0)
            q = m.group("q")
            return (
                q
                + self.replace_tokens(s, allow_ambiguous, record=not only_classlike)
                + q
            )

        return _STRING.sub(repl, code)

    def replace_selector(self, selector: str) -> str:
        """Replace class names in a CSS selector (`.foo > .bar`)."""

        def repl(m: re.Match[str]) -> str:
            tok = m.group(1)
            self.seen[tok].add(self.current_file)
            if tok in self.mapping:
                self.stats[tok] += 1
                new = self.mapping[tok]
                if not new:
                    # Dropping a class from a selector changes its meaning.
                    print(
                        f"WARNING: cannot drop .{tok} from selector in"
                        f" {self.current_file}",
                        file=sys.stderr,
                    )
                    return m.group(0)
                return "." + ".".join(new.split())
            return m.group(0)

        return re.sub(rf"\.({_TOKEN})(?![\w-])", repl, selector)

    # -- Jinja aware scanning ---------------------------------------------- #
    @staticmethod
    def split_jinja(text: str) -> Iterator[tuple[bool, str]]:
        """Split template text into (is_jinja, fragment) pairs."""
        pos = 0
        for m in re.finditer(r"\{\{.*?\}\}|\{%.*?%\}|\{#.*?#\}", text, re.DOTALL):
            if m.start() > pos:
                yield False, text[pos : m.start()]
            yield True, m.group(0)
            pos = m.end()
        if pos < len(text):
            yield False, text[pos:]

    def process_class_attr_value(self, value: str) -> str:
        """Process the value of a class attribute which may contain Jinja."""
        out = []
        for is_jinja, frag in self.split_jinja(value):
            if is_jinja:
                out.append(self.replace_in_strings(frag, allow_ambiguous=True))
            else:
                out.append(self.replace_tokens(frag))
        return "".join(out)

    def find_attr_end(self, text: str, start: int, quote: str) -> int:
        """Find the closing quote of an attribute value, skipping Jinja blocks."""
        i = start
        while i < len(text):
            if text.startswith(("{{", "{%"), i):
                end = text.find("}}" if text[i + 1] == "{" else "%}", i + 2)
                if end < 0:
                    return -1
                i = end + 2
                continue
            if text[i] == quote:
                return i
            i += 1
        return -1

    def process_html_class_attrs(self, text: str) -> str:
        out = []
        pos = 0
        pattern = re.compile(r"""(?<![\w-])class\s*=\s*(["'])""")
        while m := pattern.search(text, pos):
            quote = m.group(1)
            end = self.find_attr_end(text, m.end(), quote)
            if end < 0:
                break
            out.append(text[pos : m.end()])
            out.append(self.process_class_attr_value(text[m.end() : end]))
            pos = end
        out.append(text[pos:])
        text = "".join(out)

        # Unquoted attribute values like `<div class=text-right>`.
        def unquoted(m: re.Match[str]) -> str:
            value = self.process_class_attr_value(m.group(2)).strip()
            if not value:
                return ""
            if re.fullmatch(r"[\w-]+", value):
                return m.group(1) + value
            return f'{m.group(1)}"{value}"'

        return re.sub(r"(?<=\s)(class=)([\w-]+)(?=[\s>/])", unquoted, text)

    def process_jinja_class_kwargs(self, block: str) -> str:
        """Process `aclass="…"`-like keyword arguments and assignments."""
        pattern = re.compile(r"\b(\w*class\w*)\s*=(?!=)\s*")
        string_spans = [sm.span() for sm in _STRING.finditer(block)]
        out = []
        pos = 0
        while m := pattern.search(block, pos):
            if any(a <= m.start() < b for a, b in string_spans):
                # `class=` inside a string literal (HTML snippet), which is
                # handled as HTML class attribute.
                out.append(block[pos : m.end()])
                pos = m.end()
                continue
            # Find the end of the expression: next ',' or ')' or '%}' at depth 0.
            i, depth = m.end(), 0
            while i < len(block):
                c = block[i]
                if c in "\"'":
                    sm = _STRING.match(block, i)
                    i = sm.end() if sm else i + 1
                    continue
                if c in "([{":
                    depth += 1
                elif c in ")]}":
                    if depth == 0:
                        break
                    depth -= 1
                elif c == "," and depth == 0:
                    break
                elif block.startswith("%}", i) and depth == 0:
                    break
                i += 1
            out.append(block[pos : m.end()])
            out.append(
                self.replace_in_strings(block[m.end() : i], allow_ambiguous=True)
            )
            pos = i
        out.append(block[pos:])
        return "".join(out)

    def process_template(self, text: str) -> str:
        # 1. HTML class attributes (outside of Jinja blocks).
        text = self.process_html_class_attrs(text)
        # 2. Jinja blocks: class keyword arguments and other class-like literals.
        out = []
        for is_jinja, frag in self.split_jinja(text):
            if is_jinja and not frag.startswith("{#"):
                frag = self.process_jinja_class_kwargs(frag)
                frag = self.replace_in_strings(
                    frag, allow_ambiguous=False, only_classlike=True
                )
            out.append(frag)
        text = "".join(out)
        # 3. Inline JavaScript.
        return self.process_js(text, html_done=True)

    _JQ_CLASS_FUNCS = re.compile(
        r"""\.(addClass|removeClass|toggleClass|hasClass|classList\.add|classList\.remove"""
        r"""|classList\.toggle|classList\.contains)\(\s*(["'])(.*?)\2"""
    )
    _JQ_SELECTOR_FUNCS = re.compile(
        r"""(\$|\.find|\.closest|\.is|\.children|\.parents|\.parent|\.filter|\.not"""
        r"""|\.has|\.siblings|\.next|\.prev|querySelector|querySelectorAll)"""
        r"""\(\s*(["'])(.*?)\2"""
    )

    def process_js(self, text: str, html_done: bool = False) -> str:
        if not html_done:
            text = self.process_html_class_attrs(text)
        text = self._JQ_CLASS_FUNCS.sub(
            lambda m: (
                f".{m.group(1)}({m.group(2)}"
                f"{self.replace_tokens(m.group(3))}{m.group(2)}"
            ),
            text,
        )
        text = self._JQ_SELECTOR_FUNCS.sub(
            lambda m: (
                f"{m.group(1)}({m.group(2)}"
                f"{self.replace_selector(m.group(3))}{m.group(2)}"
            ),
            text,
        )
        # jQuery element construction: {'class': 'btn btn-default'}
        text = re.sub(
            r"""(["']class["']\s*:\s*)(["'])(.*?)\2""",
            lambda m: (
                m.group(1) + m.group(2) + self.replace_tokens(m.group(3)) + m.group(2)
            ),
            text,
        )
        return text

    def process_css(self, text: str) -> str:
        # Declarations hardly contain anything looking like `.classname`, apart
        # from file names in `url(…)`, which we leave alone.
        parts = re.split(r"(url\([^)]*\))", text)
        return "".join(
            p if p.startswith("url(") else self.replace_selector(p) for p in parts
        )

    def process_python(self, text: str) -> str:
        return self.replace_in_strings(text, allow_ambiguous=False, only_classlike=True)

    def process_file(self, path: pathlib.Path) -> str:
        self.current_file = str(path.relative_to(REPO))
        text = path.read_text(encoding="utf-8")
        handler: Callable[[str], str] = {
            ".tmpl": self.process_template,
            ".js": self.process_js,
            ".css": self.process_css,
            ".py": self.process_python,
        }[path.suffix]
        return handler(text)


def iter_files() -> Iterator[pathlib.Path]:
    for pattern in FILE_GLOBS:
        for path in sorted(REPO.glob(pattern)):
            if (
                path.name.endswith(".min.js")
                or path.name == pathlib.Path(__file__).name
            ):
                continue
            yield path


def known_classes(target: str) -> set[str]:
    """Class names defined by our stylesheets (and the target Bootstrap)."""
    classes: set[str] = set()
    for css in [
        REPO / "static" / f"bootstrap-{target[0]}" / "css" / "bootstrap.min.css",
        *REPO.glob("static/*.css"),
        REPO / "static" / "selectize" / f"selectize.bootstrap{target[0]}.css",
        REPO / "static" / "fontawesome" / "css" / "all.min.css",
    ]:
        if css.exists():
            classes |= set(re.findall(rf"\.({_TOKEN})", css.read_text()))
    return classes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument(
        "--to",
        required=True,
        choices=sorted(MAPPINGS),
        help="target Bootstrap major version, or 5-cleanup for our own helper classes",
    )
    parser.add_argument(
        "--category",
        "-c",
        action="append",
        help="only apply the given categories of mappings",
    )
    parser.add_argument(
        "--dry-run", "-n", action="store_true", help="do not write any changes"
    )
    parser.add_argument(
        "--report",
        action="store_true",
        help="list all class names found in class contexts",
    )
    args = parser.parse_args()

    categories = MAPPINGS[args.to]
    selected = args.category or [c for c in categories if c != "drop"]
    for c in selected:
        if c not in categories:
            parser.error(f"unknown category {c!r}, choose from {sorted(categories)}")
    mapping: Mapping = {}
    for c in selected:
        mapping.update(categories[c])
    if args.report:
        mapping = {}

    migrator = Migrator(mapping)
    changed = 0
    for path in iter_files():
        new = migrator.process_file(path)
        if new != path.read_text(encoding="utf-8"):
            changed += 1
            if not args.dry_run and not args.report:
                path.write_text(new, encoding="utf-8")

    if args.report:
        known = known_classes(args.to)
        all_mapped = {k for m in categories.values() for k in m}
        for tok, files in sorted(migrator.seen.items()):
            status = (
                "mapped"
                if tok in all_mapped
                else "known"
                if tok in known
                else "UNKNOWN"
            )
            print(
                f"{status:8} {tok:40} {len(files):3} {', '.join(sorted(files))[:100]}"
            )
        return 0

    for tok, n in migrator.stats.most_common():
        print(f"{n:5} {tok} -> {mapping[tok] or '(dropped)'}")
    print(f"{changed} files {'would be ' if args.dry_run else ''}changed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
