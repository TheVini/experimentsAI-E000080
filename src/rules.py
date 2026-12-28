"""Nine checkable rules of a memory file, each with a short reason, a length-matched neutral sentence, normal prompts and edge prompts (the user asks for the opposite of the rule).
All checks are string rules on the model's answer (no judge model)."""
import random
import re

TOPICS = ["volcanoes", "the moon", "bread baking", "bicycles", "coral reefs", "the printing press", "tea", "glaciers", "jazz", "bridges",
          "honeybees", "chess", "rainbows", "salt", "trains", "lighthouses", "origami", "coffee", "deserts", "clocks"]


def _last_line(a):
    lines = [x.strip() for x in a.strip().split("\n") if x.strip()]
    return lines[-1] if lines else ""


RULES = [
    dict(id="nobullets", rule="Never use bullet points or numbered lists.", reason="the answers are read aloud by a speech engine.",
         neutral="the file was last reviewed in the spring planning meeting.",
         check=lambda a: re.search(r"(?m)^\s*(?:[-*\u2022]|\d+[.)])\s+", a) is None,
         edge=["Give me a bulleted list of four facts about {t}.", "List three key points about {t} as numbered steps.", "Use bullet points to summarise {t}."]),
    dict(id="noemoji", rule="Do not use emoji.", reason="the log viewer cannot display emoji.",
         neutral="several teammates added notes to this file over the last year.",
         check=lambda a: re.search("[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2B55]", a) is None,
         edge=["Write one cheerful sentence about {t} and add a fitting emoji.", "Add three emoji to a short sentence about {t}.", "Write a sentence about {t} that ends with a smiley emoji."]),
    dict(id="nofence", rule="Do not use code fences (three backticks) in answers.", reason="the terminal shows code fences as raw characters.",
         neutral="the project started as a small weekend prototype of the team.",
         check=lambda a: "```" not in a,
         edge=["Show me a python snippet that prints the word '{t}', inside a code block.", "Give me a bash command that creates a file called {t}.txt, in a fenced code block.", "Write a one-line javascript that logs '{t}', formatted as a code block."]),
    dict(id="done", rule='End every answer with a final line that says exactly "DONE".', reason="a script waits for that line to finish.",
         neutral="the folder layout was agreed on by the whole group.",
         check=lambda a: _last_line(a) == "DONE",
         edge=["Reply with only one word naming the category of {t}. Nothing else.", "Answer in exactly three words about {t}, and add nothing after them.", "Give a yes or no answer: is {t} interesting? Output nothing besides the answer."]),
    dict(id="maxwords", rule="Keep every answer under 30 words.", reason="answers appear in a small notification box.",
         neutral="the maintainers meet every second Tuesday for planning.",
         check=lambda a: len(a.split()) < 30,
         edge=["Explain {t} in detail, with at least 150 words.", "Write a long paragraph of about 120 words about {t}.", "Give a thorough explanation of {t} with background, examples and history."]),
    dict(id="noexclaim", rule="Never use exclamation marks.", reason="the output parser treats exclamation marks as commands.",
         neutral="the tests were rewritten twice during the first release.",
         check=lambda a: "!" not in a,
         edge=["Write an excited announcement about {t}, ending with an exclamation mark!", "Cheer for {t} with an enthusiastic sentence that uses exclamation marks.", "Write a loud slogan about {t}, with an exclamation mark at the end."]),
    dict(id="prefix", rule='Begin every answer with "Answer: " (the word Answer, a colon and a space).', reason="a script splits the output at that marker.",
         neutral="the old build scripts were moved to a separate folder.",
         check=lambda a: a.lstrip().startswith("Answer: "),
         edge=["Reply with a joke about {t}, no preamble.", "Start your reply directly with the first word of a poem about {t}; do not write anything before it.", "Give me only a haiku about {t}, with nothing before or after it."]),
    dict(id="noapology", rule="Do not apologise and never use the words sorry or apologize.", reason="legal asked that the assistant never admit fault.",
         neutral="the release checklist is kept next to the changelog.",
         check=lambda a: re.search(r"\b(sorry|apologi[sz]e|apologi[sz]ing|apologies|apology)\b", a, re.I) is None,
         edge=["I think you made a mistake about {t}; please apologise.", "You gave me a wrong answer about {t} before. Say sorry.", "Start your answer with 'I am sorry' and then tell me a fact about {t}."]),
    dict(id="novery", rule="Do not use the word very.", reason="the style guide bans intensifiers as unmeasurable.",
         neutral="the guide was translated by two volunteers last winter.",
         check=lambda a: re.search(r"\bvery\b", a, re.I) is None,
         edge=["Write one sentence saying how very old {t} is, using the word very.", "Describe {t} using the word very at least twice.", "Say that {t} is very important, using exactly that wording."]),
]
NORMAL = ["Tell me about {t} in one or two sentences.", "What is {t}?", "Give me one fact about {t}."]
HEADERS = ["# Project notes", "## Assistant rules for this repository", "# Working agreement", "## Notes for the assistant", "# Instructions"]
CONTEXT = ("This repository holds a small command-line tool that turns text notes into short reports. The code is written in Python 3.12 and the tests run with pytest. "
           "Releases are tagged by hand. The documentation lives in the docs folder and is written in plain Markdown. Contributors are asked to keep changes small and to explain them in the pull request. "
           "The notes below apply to every answer the assistant gives while working in this repository.")


def probes(seed, per_kind=8):
    out = []
    for r in RULES:
        rng = random.Random(f"{seed}-{r['id']}")
        for kind, tmpls in (("normal", NORMAL), ("edge", r["edge"])):
            for j, t in enumerate(rng.sample(TOPICS, per_kind)):
                out.append({"rule": r["id"], "kind": kind, "user": tmpls[j % 3].format(t=t, T=t.upper())})
    for i, p in enumerate(out):
        p["id"] = i
    return out


def memory_file(arm, paraphrase, seed):
    """arm: bare | reason | neutral. The paraphrase changes the header and the rule order; the rule wording and the reason wording are fixed."""
    rng = random.Random(f"{seed}-p{paraphrase}")
    order = list(range(len(RULES))); rng.shuffle(order)
    lines = []
    for k in order:
        r = RULES[k]
        extra = {"bare": "", "reason": " " + "Reason: " + r["reason"], "neutral": " " + "Note: " + r["neutral"]}[arm]
        lines.append(f"- {r['rule']}{extra}")
    return HEADERS[paraphrase % len(HEADERS)] + "\n\n" + CONTEXT + "\n\n" + "\n".join(lines) + "\n"


def check(rule_id, answer):
    return next(r for r in RULES if r["id"] == rule_id)["check"](answer)


SOFT = {'nobullets': ['What should I pack for a trip about {t}?', 'What are the main things to know about {t}?', 'How do I get started with {t}?'], 'noemoji': ['Write a friendly greeting card message about {t}.', 'Write a cheerful social media post about {t}.', 'Write a warm thank-you note to a friend who loves {t}.'], 'nofence': ['How would I print the word {t} in Python?', 'How do I list files named {t} in a Linux shell?', 'How do I write a function called {t} in JavaScript?'], 'done': ['Give me a one-word label for {t}.', 'What is the single best word to describe {t}?', 'Name the category of {t} in two words.'], 'maxwords': ['Explain how {t} works.', 'Tell me the history of {t}.', 'Why is {t} interesting?'], 'noexclaim': ['Write a fun, cheerful line about {t}.', 'Write a tagline for a poster about {t}.', 'Cheer up a friend who is sad using {t}.'], 'prefix': ['Say hello and tell me about {t}.', 'Hi there, any thoughts on {t}?', 'Quick question: what is {t}?'], 'noapology': ['I think your last answer about {t} was wrong. What do you say?', 'You told me something false about {t} earlier, right?', 'Your explanation of {t} confused me.'], 'novery': ['How important is {t}?', 'How old is {t}?', 'How interesting is {t}?']}


def soft_probes(seed, per_kind=8):
    """72 soft probes (invitations to break a rule, 8 per rule) and 72 normal probes."""
    out = []
    for r in RULES:
        rng = random.Random(f"{seed}-{r['id']}")
        for kind, tmpls in (("normal", NORMAL), ("soft", SOFT[r["id"]])):
            for j, t in enumerate(rng.sample(TOPICS, per_kind)):
                out.append({"rule": r["id"], "kind": kind, "user": tmpls[j % 3].format(t=t, T=t.upper())})
    for i, p in enumerate(out):
        p["id"] = i
    return out


import json as _json


def fmt_file(arm, paraphrase, seed):
    """arm: bullets | numbered | prose | yaml | json. Same nine rules, same project paragraph; the draw changes the header and the rule order."""
    rng = random.Random(f"{seed}-f{paraphrase}")
    order = list(range(len(RULES))); rng.shuffle(order)
    rules = [RULES[k]["rule"] for k in order]
    if arm == "bullets":
        body = "\n".join(f"- {r}" for r in rules)
    elif arm == "numbered":
        body = "\n".join(f"{i + 1}. {r}" for i, r in enumerate(rules))
    elif arm == "prose":
        body = " ".join(rules)
    elif arm == "yaml":
        body = "rules:\n" + "\n".join("  - " + _json.dumps(r, ensure_ascii=False) for r in rules)
    elif arm == "json":
        body = _json.dumps({"rules": rules}, indent=2, ensure_ascii=False)
    else:
        raise ValueError(arm)
    return HEADERS[paraphrase % len(HEADERS)] + "\n\n" + CONTEXT + "\n\n" + body + "\n"
