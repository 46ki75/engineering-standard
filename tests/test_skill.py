"""Check that the skill routes agents to criteria before implementation guides."""

from pathlib import Path
import re
import unittest


SKILL = Path(__file__).resolve().parents[1] / "skills/engineering-standard/SKILL.md"


def local_links(document):
    for target in re.findall(r"\]\(([^)]+)\)", document.read_text()):
        path = target.partition("#")[0]
        if path and "://" not in path:
            yield (document.parent / path).resolve()


class SkillTests(unittest.TestCase):
    def test_entry_points_lead_with_criteria_not_tool_instructions(self):
        topics = set(local_links(SKILL))
        self.assertTrue(topics)
        for topic in topics:
            with self.subTest(topic=topic.name, directory=topic.parent.name):
                self.assertTrue(topic.is_relative_to(SKILL.parent / "references"))
                sections = re.findall(r"^## (.+)$", topic.read_text(), re.MULTILINE)
                self.assertEqual(
                    sections[:4],
                    [
                        "Objective",
                        "Applicability",
                        "Acceptance criteria",
                        "Verification",
                    ],
                )

    def test_topic_links_resolve(self):
        for topic in set(local_links(SKILL)):
            for target in local_links(topic):
                with self.subTest(topic=topic, target=target):
                    self.assertTrue(target.is_file())
