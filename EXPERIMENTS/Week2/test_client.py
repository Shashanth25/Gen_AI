
import unittest

from llm_client import LLMProvider, LLMClient


class FakeProvider(LLMProvider):

    def generate(self, prompt: str) -> str:
        return "Fake AI response: " + prompt


class TestLLMClient(unittest.TestCase):

    def setUp(self):
        self.provider = FakeProvider()
        self.client = LLMClient(self.provider)

    def test_generate(self):

        result = self.client.generate("Hello AI")

        self.assertEqual(
            result,
            "Fake AI response: Hello AI"
        )

    def test_empty_prompt_is_rejected(self):

        with self.assertRaises(ValueError):
            self.client.generate("")


if __name__ == "__main__":
    unittest.main()
