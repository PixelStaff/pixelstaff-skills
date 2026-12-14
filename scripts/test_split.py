"""What each per-skill README may claim. Run: python3 -m unittest discover -s scripts"""
import unittest

import split


def readme(*mcps):
    return split.readme({"slug": "demo", "title": "Demo", "summary": "s", "requires_mcp": list(mcps)})


class ReadmeClaims(unittest.TestCase):
    def test_coming_soon_connector_gets_no_command(self):
        text = readme("gmail")
        self.assertNotIn("claude mcp add", text)
        self.assertNotIn("in testing is added", text)
        self.assertIn("`gmail` connector (MCP) for live data. It is **coming soon**", text)

    def test_testing_connector_shows_the_command_as_in_testing(self):
        text = readme("retail-media")
        self.assertIn("claude mcp add --transport http pixelstaff-retail-media", text)
        self.assertIn("A connector that is in testing is added like this", text)

    def test_no_forced_yes_claim(self):
        for text in (readme("gmail"), readme("retail-media")):
            self.assertNotIn("needs your yes", text)
            self.assertNotIn("after your yes", text)


if __name__ == "__main__":
    unittest.main()
