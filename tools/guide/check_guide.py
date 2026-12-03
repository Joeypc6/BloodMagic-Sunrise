# Checks the Blood Magic W guide: guide.json parses, recipe ids exist (and are of a type the guide draws),
# item ids are ported, links resolve, every page is reachable from index.md by links.
# Usage: python check_guide.py <bloodmagic-fork>/assets/bloodmagic/ae2guide <bloodmagic-fork>
import json, os, posixpath, re, sys

guide_dir, mod_dir = sys.argv[1], sys.argv[2]
errors = []
guide = json.load(open(os.path.join(guide_dir, "guide.json"), encoding="utf-8"))
kinds = {"minecraft:crafting_shaped", "minecraft:crafting_shapeless", "minecraft:crafting_transmute", "minecraft:smelting",
         "minecraft:blasting", "minecraft:smoking", "minecraft:stonecutting", "minecraft:smithing_transform"} | set(guide["recipe_types"])
ported = set()
for sub in ("item", "block"):
    for f in os.listdir(os.path.join(mod_dir, "data/bloodmagic/sunrise", sub)):
        ported.add("bloodmagic:" + f.rsplit(".", 1)[0])
recipe_dir = os.path.join(mod_dir, "data/bloodmagic/recipe")

pages = {}
for root, _, files in os.walk(guide_dir):
    for f in files:
        if f.endswith(".md"):
            p = os.path.relpath(os.path.join(root, f), guide_dir).replace(os.sep, "/")
            pages[p] = open(os.path.join(root, f), encoding="utf-8").read()

links = {}
for p, text in pages.items():
    if "\r" in text:
        errors.append(f"{p}: CRLF")
    for m in re.finditer(r'<(Recipe|RecipeFor) id="([^"]+)"', text):
        tag, rid = m.groups()
        ns, path = rid.split(":", 1)
        f = os.path.join(recipe_dir, path + ".json")
        if ns != "bloodmagic" or not os.path.isfile(f):
            errors.append(f"{p}: recipe {rid} missing")
            continue
        t = json.load(open(f, encoding="utf-8"))["type"]
        if t not in kinds:
            errors.append(f"{p}: recipe {rid} has type {t} the guide doesn't draw")
    ids = re.findall(r'<ItemLink id="([^"]+)"', text)
    fm = text.split("\n---", 1)[0]
    ids += re.findall(r"^\s+- (\S+)$", fm, re.M)
    ids += re.findall(r"^\s+icon: (\S+)$", fm, re.M)
    for i in ids:
        if i.startswith("bloodmagic:") and i not in ported:
            errors.append(f"{p}: item {i} not ported")
    m = re.search(r"^\s+parent: (\S+)$", fm, re.M)
    if m and m.group(1) not in pages:
        errors.append(f"{p}: parent {m.group(1)} missing")
    out = set()
    for t in re.findall(r"\]\(([^)]+\.md)\)", text):
        r = posixpath.normpath(posixpath.join(posixpath.dirname(p), t))
        if r not in pages:
            errors.append(f"{p}: link {t} -> {r} missing")
        out.add(r)
    links[p] = out
    for s in re.findall(r'<ImportStructure src="/([^"]+)"', text):
        sp = os.path.join(guide_dir, s)
        if not os.path.isfile(sp):
            errors.append(f"{p}: scene {s} missing")
            continue
        for b in json.load(open(sp, encoding="utf-8"))["blocks"]:
            if b[3].startswith("bloodmagic:") and b[3] not in ported:
                errors.append(f"{s}: block {b[3]} not ported")

seen, todo = set(), ["index.md"]
while todo:
    p = todo.pop()
    if p in seen or p not in pages:
        continue
    seen.add(p)
    todo += links[p]
for p in sorted(set(pages) - seen):
    errors.append(f"{p}: not reachable from index.md")

for e in errors:
    print(e)
print(f"{len(pages)} pages, {len(errors)} problems")
