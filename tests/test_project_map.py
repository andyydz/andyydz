import unittest

from scripts.update_project_map import generate_svg, node_radius, palette_for


class ProjectMapTests(unittest.TestCase):
    def test_node_radius_decreases_as_repository_count_grows(self):
        repo = {"name": "python-soc-automation", "yearly_commits": 8, "stars": 2}

        self.assertGreater(
            node_radius(repo, 0, 9),
            node_radius(repo, 0, 18),
        )
        self.assertGreater(
            node_radius(repo, 0, 18),
            node_radius(repo, 0, 30),
        )

    def test_repeated_category_gets_a_similar_gradient_color(self):
        first = palette_for("Python", 0, "python-one", 0)
        second = palette_for("Python", 1, "python-two", 1)
        scaled_colors = {
            palette_for("Python", index, f"python-{index}", index, 30)
            for index in range(30)
        }

        self.assertNotEqual(first, second)
        self.assertEqual(len(scaled_colors), 30)
        self.assertEqual(len(first), 7)
        self.assertEqual(len(second), 7)

    def test_generated_svg_defines_gradients_for_each_node_color(self):
        repos = [
            {
                "name": "python-one",
                "language": "Python",
                "stars": 0,
                "latest_commit": None,
                "url": "https://github.com/andyydz/python-one",
            },
            {
                "name": "python-two",
                "language": "Python",
                "stars": 0,
                "latest_commit": None,
                "url": "https://github.com/andyydz/python-two",
            },
        ]

        svg = generate_svg("dark", repos, 0)

        self.assertIn('id="node-0f2c3d"', svg)
        self.assertIn("fill=\"url(#node-", svg)
        self.assertEqual(svg.count("<linearGradient id=\"node-"), 2)


if __name__ == "__main__":
    unittest.main()
