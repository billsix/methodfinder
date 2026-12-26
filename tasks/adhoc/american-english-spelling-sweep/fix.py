#!/usr/bin/env python3
"""Rewrite British spellings in this repository's own prose to American ones.

Run from anywhere in the repository::

    python3 tasks/adhoc/american-english-spelling-sweep/fix.py [--dry-run]

Only prose is changed: Markdown, reStructuredText and Org text outside code spans, and
the comment lines of source files. A word is left alone when it looks like part of a
name, a path, a link or code (see ``is_prose_word``), and a line holding one of
``KEPT`` is left whole. ``PATHS`` and ``KEPT`` are this repository's own. A second run
changes nothing. ``--dry-run`` prints what would change, by top-level folder, and
writes nothing.
"""

import collections
import pathlib
import re
import subprocess
import sys

#: The git pathspecs searched: this repository's own prose.
PATHS: tuple[str, ...] = ('.',)

#: A line holding one of these is left as it is.
KEPT: tuple[str, ...] = ('licence = "',)

#: Never searched, in any repository: records, vendored packages, license texts, and
#: this task's own files, which quote the British forms on purpose.
EXCLUDED: tuple[str, ...] = (
    ":(exclude)tasks/archive",
    ":(exclude)tasks/review",
    ":(exclude)tasks/adhoc/american-english-spelling-sweep",
    ":(exclude)tasks/american-english-spelling-sweep.md",
    ":(exclude)*.emacs.d/*",
    ":(exclude)*.patch",
    ":(exclude)*.diff",
    ":(exclude)LICENSE*",
    ":(exclude)*/LICENSE*",
    ":(exclude)COPYING*",
    ":(exclude)*/COPYING*",
    ":(exclude)*.lock",
    ":(exclude)constraints.txt",
)

# The verb endings that follow an "-is" or "-ys" stem: "organis" + "ation".
ENDINGS: str = r"(?=(?:e|ed|es|ing|er|ers|ation|ations|able)$)"

#: (pattern, replacement) pairs, tried in order on a lowercased word; the first match
#: is applied wherever it occurs in the word. A pattern ending in ``ENDINGS`` matches
#: only before a verb ending, so "organism", "optimistic" and "parenthesis" stay.
RULES: tuple[tuple[re.Pattern[str], str], ...] = tuple(
    (re.compile(pattern), replacement)
    for pattern, replacement in (
        # -our
        (r"behaviour", "behavior"),
        (r"colour", "color"),
        (r"favour", "favor"),
        (r"flavour", "flavor"),
        (r"honour", "honor"),
        (r"neighbour", "neighbor"),
        (r"^labour", "labor"),
        # doubled l before a suffix
        (r"labell(?=ed|ing)", "label"),
        (r"modell(?=ed|ing)", "model"),
        (r"travell(?=ed|ing|er)", "travel"),
        (r"cancell(?=ed|ing)", "cancel"),
        (r"signall(?=ed|ing)", "signal"),
        # -ise and -yse verbs
        (r"(recogn|organ|initial|normal|optim|minim|maxim|summar|synchron|general"
         r"|special|standard|custom|priorit|categor|serial|visual|util|virtual"
         r"|internal|singular|emphas|real|parenthes)is" + ENDINGS, r"\1iz"),
        (r"analys(?=(?:e|ed|ing|er|ers)$)", "analyz"),
        # -re, -ce, -ogue
        (r"^centred$", "centered"),
        (r"^centring$", "centering"),
        (r"^(re)?centre(s?)$", r"\1center\2"),
        (r"^fibre(s?)$", r"fiber\1"),
        (r"^((?:kilo|centi|milli)?)metre(s?)$", r"\1meter\2"),
        (r"^licence(s?)$", r"license\1"),
        (r"^defence(s?)$", r"defense\1"),
        (r"^catalogu(?=ed$|ing$)", "catalog"),
        (r"^(cata|ana)logue(s?)$", r"\1log\2"),
        # single words
        (r"artefact", "artifact"),
        (r"judgement", "judgment"),
        (r"^sizeable$", "sizable"),
        (r"^towards$", "toward"),
        (r"^whilst$", "while"),
        (r"^amongst$", "among"),
        (r"^learnt$", "learned"),
        (r"^grey", "gray"),
        (r"^maths$", "math"),
    )
)

#: Files read as prose from top to bottom.
PROSE_SUFFIXES: frozenset[str] = frozenset({".md", ".rst", ".org"})

#: Comment markers by file suffix (or whole name); a line is searched when, stripped,
#: it starts with one.
HASH: tuple[str, ...] = ("#",)
SLASH: tuple[str, ...] = ("//", "/*", "*")
COMMENT_MARKERS: dict[str, tuple[str, ...]] = {
    **dict.fromkeys(
        (".py", ".sh", ".bash", ".zsh", ".toml", ".yml", ".yaml", ".cfg", ".ini", ".mk",
         ".cmake", ".rb", ".pl", ".nu", "Makefile", "Dockerfile", "CMakeLists.txt",
         ".gitignore", ".dockerignore"),
        HASH,
    ),
    **dict.fromkeys(
        (".c", ".h", ".cpp", ".hpp", ".cc", ".cxx", ".hh", ".rs", ".js", ".ts", ".java",
         ".kt", ".kts", ".go", ".swift", ".cs", ".glsl", ".vert", ".frag", ".gradle",
         ".scala", ".zig", ".css"),
        SLASH,
    ),
    **dict.fromkeys((".el", ".lisp", ".scm", ".rkt", ".ss"), (";",)),
    **dict.fromkeys((".s", ".S", ".asm"), ("#", ";")),
    **dict.fromkeys((".lean", ".hs", ".lua", ".sql"), ("--",)),
    **dict.fromkeys((".tex", ".sty"), ("%",)),
}

# A run of letters: one candidate word.
WORD: re.Pattern[str] = re.compile(r"[A-Za-z]+")
# A span of inline code in Markdown or reStructuredText: `name` or ``name``.
CODE_SPAN: re.Pattern[str] = re.compile(r"``[^`]*``|`[^`]*`")
# The C preprocessor lines that begin with "#" and are not comments.
PREPROCESSOR: re.Pattern[str] = re.compile(
    r"#\s*(include|define|if|ifdef|ifndef|else|elif|endif|pragma|undef|error)\b",
)

#: A word touching one of these on its left, or one of these on its right, is part of
#: a name, a path, a flag or code, not prose.
LEFT_OF_A_NAME: str = "_./\\@$%=<&:#~-+*{[\"'"
RIGHT_OF_A_NAME: str = "_(/\\=:{[<\"'*"


def american(word: str) -> str:
    """The American spelling of a word, in the same case; the word if none applies."""
    lowered: str = word.lower()
    pattern: re.Pattern[str]
    replacement: str
    for pattern, replacement in RULES:
        changed: str = pattern.sub(replacement, lowered)
        if changed != lowered:
            return changed.capitalize() if word[0].isupper() else changed
    return word


def is_prose_word(line: str, start: int, end: int) -> bool:
    """Whether the word ``line[start:end]`` reads as prose.

    A lowercase or capitalized word, standing apart from the characters that join the
    parts of a name, a flag, a path or a call, in a chunk of text with no slash,
    backslash or ``@`` in it and no file extension.
    """
    word: str = line[start:end]
    if not (word.islower() or word.istitle()):
        return False
    before: str = line[start - 1] if start > 0 else " "
    after: str = line[end] if end < len(line) else " "
    if before == "-":
        # "re-labelled" is prose; "--colour" and " -colour" are flags
        if start < 2 or not line[start - 2].isalpha():
            return False
    elif before in LEFT_OF_A_NAME or before.isdigit():
        return False
    if after in RIGHT_OF_A_NAME or line[end:].lstrip().startswith("="):
        return False
    if after == "." and end + 1 < len(line) and line[end + 1].isalnum():
        return False
    chunk_start: int = max(line.rfind(" ", 0, start), line.rfind("\t", 0, start)) + 1
    chunk_end: int = len(line)
    position: int
    for position in range(end, len(line)):
        if line[position].isspace():
            chunk_end = position
            break
    chunk: str = line[chunk_start:chunk_end]
    # two or more hyphens: a slug such as "label-colour-rule", not a compound word
    if chunk.count("-") >= 2:
        return False
    return not any(mark in chunk for mark in ("/", "\\", "@", "www.", "="))


def rewritten_line(line: str, counts: collections.Counter[str]) -> str:
    """One prose line with its British words replaced, counting each one changed."""
    if any(kept in line for kept in KEPT):
        return line
    code_spans: list[tuple[int, int]] = [
        (match.start(), match.end()) for match in CODE_SPAN.finditer(line)
    ]

    def replaced(match: re.Match[str]) -> str:
        start: int = match.start()
        end: int = match.end()
        if any(low <= start < high for low, high in code_spans):
            return match.group(0)
        changed: str = american(word=match.group(0))
        if changed == match.group(0) or not is_prose_word(line=line, start=start, end=end):
            return match.group(0)
        counts[match.group(0).lower()] += 1
        return changed

    return WORD.sub(replaced, line)


def rewritten(name: str, text: str, counts: collections.Counter[str]) -> str:
    """A file's text with the British words in its prose replaced."""
    path: pathlib.PurePath = pathlib.PurePath(name)
    lines: list[str] = text.splitlines(keepends=True)
    if path.suffix in PROSE_SUFFIXES:
        result: list[str] = []
        in_fence: bool = False
        line: str
        for line in lines:
            if line.lstrip().startswith(("```", "~~~")):
                in_fence = not in_fence
                result.append(line)
            elif in_fence or line.startswith("    ") or line.startswith("\t"):
                result.append(line)
            else:
                result.append(rewritten_line(line=line, counts=counts))
        return "".join(result)
    markers: tuple[str, ...] | None = COMMENT_MARKERS.get(
        path.suffix,
        COMMENT_MARKERS.get(path.name),
    )
    if markers is None:
        return text
    return "".join(
        rewritten_line(line=line, counts=counts)
        if line.lstrip().startswith(markers)
        and not line.lstrip().startswith("#!")
        and not (path.suffix in {".s", ".S", ".asm"} and PREPROCESSOR.match(line.lstrip()))
        else line
        for line in lines
    )


def main() -> int:
    """Rewrite every searched file in place, or with ``--dry-run`` only count."""
    dry_run: bool = "--dry-run" in sys.argv[1:]
    root: pathlib.Path = pathlib.Path(
        subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip(),
    )
    listed: str = subprocess.run(
        ["git", "ls-files", "-z", "--", *PATHS, *EXCLUDED],
        capture_output=True,
        text=True,
        check=True,
        cwd=root,
    ).stdout
    words: collections.Counter[str] = collections.Counter()
    folders: collections.Counter[str] = collections.Counter()
    changed_files: list[str] = []
    name: str
    for name in filter(None, listed.split("\0")):
        path: pathlib.Path = root / name
        if path.is_symlink() or not path.is_file():
            continue
        try:
            before: str = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        counts: collections.Counter[str] = collections.Counter()
        after: str = rewritten(name=name, text=before, counts=counts)
        if after == before:
            continue
        changed_files.append(name)
        words.update(counts)
        folders[name.split("/")[0] if "/" in name else "(top level)"] += sum(
            counts.values(),
        )
        if not dry_run:
            path.write_text(after, encoding="utf-8")
    print(f"{len(changed_files)} files, {sum(words.values())} words")
    print("by folder:", ", ".join(f"{k} {v}" for k, v in folders.most_common()))
    print("words:", ", ".join(f"{k} {v}" for k, v in words.most_common(40)))
    if "--files" in sys.argv[1:]:
        print("\n".join(changed_files))
    return 0


if __name__ == "__main__":
    sys.exit(main())
