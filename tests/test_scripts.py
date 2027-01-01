import json, re, subprocess, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "skills/ui-terminology/scripts"


def run(script, *args):
    done = subprocess.run([sys.executable, SCRIPTS / script, *args], capture_output=True, text=True, cwd=tempfile.gettempdir())
    return done.stdout + done.stderr


def check(text, *args, name="page.html"):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder, name)
        path.write_text(text, "utf-8")
        return run("check.py", *args, str(path))


class Lookup(unittest.TestCase):
    def test_ordinary_word_is_in_all_three(self):
        out = run("lookup.py", "Edit")
        self.assertNotIn("not found", out)
        self.assertIn("Edit  =  Rediger", out)

    def test_invented_word_is_in_none(self):
        self.assertEqual(run("lookup.py", "Adjust details").count("not found"), 3)

    def test_danish_finds_the_english(self):
        self.assertIn("Turn Off  =  Slå fra", run("lookup.py", "--danish", "slå fra"))

    def test_meaning_searches_definitions(self):
        self.assertIn("network password", run("lookup.py", "--limit", "50", "--meaning", "password log network"))

    def test_apostrophes_and_dots_do_not_matter(self):
        self.assertNotIn("apple: not found", run("lookup.py", "Don't Allow", "Loading"))


class Check(unittest.TestCase):
    def test_avoided_word_names_the_better_one(self):
        self.assertRegex(check("<button>Maybe later</button>"), r"AVOID +Maybe later +-> +Not Now")

    def test_avoided_danish_word_names_the_better_one(self):
        self.assertRegex(check("<h2>Slettede filer</h2>", "--danish"), r"AVOID +Slettede filer +-> +Slettet for nylig")

    def test_known_words_pass(self):
        self.assertIn("2 texts: 0 avoid, 0 unknown, 0 mixed", check("<button>Save</button>\n<button>Cancel</button>"))

    def test_unknown_label_has_its_line(self):
        self.assertRegex(check("<p>\n<button>Hydrate the widget</button>"), r"UNKNOWN +Hydrate the widget +\S+:2")

    def test_attributes_are_read_and_code_is_not(self):
        out = check('<script>"Frobnicate"</script><code>Frobnicate</code><input placeholder="Zorble it">')
        self.assertIn("Zorble it", out)
        self.assertNotIn("Frobnicate", out)

    def test_two_spellings(self):
        self.assertIn("MIXED    Not now / Not Now", check("<b>Not Now</b><b>Not now</b>").replace("Not Now / Not now", "Not now / Not Now"))

    def test_json(self):
        self.assertIn("UNKNOWN  Zorble it", check(json.dumps({"a": {"b": "Zorble it"}}), name="en.json"))

    def test_the_projects_own_words_pass(self):
        with tempfile.NamedTemporaryFile("w", suffix=".md") as own:
            own.write("| Word | What |\n| --- | --- |\n| Zorble it | ours |\n")
            own.flush()
            self.assertIn("0 unknown", check("<b>Zorble it</b>", "--terms", own.name))


class Skills(unittest.TestCase):
    def test_names_and_descriptions(self):
        found = list((ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(found), 3)
        for path in found:
            head = path.read_text("utf-8").split("---")[1]
            self.assertEqual(re.search("name: (.*)", head)[1], path.parent.name)
            self.assertLessEqual(len(re.search("description: (.*)", head)[1]), 1024)

    def test_links_inside_the_repository_work(self):
        for path in ROOT.rglob("*.md"):
            for target in re.findall(r"\]\(([^)#]+)", path.read_text("utf-8")):
                if "://" not in target:
                    self.assertTrue((path.parent / target).exists(), f"{path}: {target}")


if __name__ == "__main__":
    unittest.main()
