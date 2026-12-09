import unittest
from src.bioagent_agent import providers
from src.bioagent_agent.providers.enum import Providers
from src.bioagent_agent.providers.config import ModelConfig 
from pydantic import ValidationError

class TestModelConfig(unittest.TestCase):

    def test_model_config(self):

        config = ModelConfig(
            providers=Providers.OPENROUTER,
            model="meta/muse-ember-1.1:free"
        )

        self.assertEqual(config.providers, Providers.OPENROUTER)
        self.assertEqual(config.model, "meta/muse-ember-1.1:free")
        self.assertEqual(config.temperature, 0.2)
        self.assertEqual(config.top_p, 0.75)
        self.assertEqual(config.max_tokens, 1050)
        self.assertTrue(config.streaming)
        self.assertEqual(config.timeout, 60.0)
        self.assertEqual(config.max_retries, 2)

    def test_false_provider(self):
        with self.assertRaises(ValidationError):
            ModelConfig(
                providers="invalid_provider",
                model="test-model"
            )


    def test_negative_temperature(self):
        with self.assertRaises(ValidationError):
            ModelConfig(
                providers=Providers.OPENROUTER,
                model="test-model",
                temperature=-1.0
            )


    def test_false_top_p(self):
        with self.assertRaises(ValidationError):
            ModelConfig(
                providers=Providers.OPENROUTER,
                model="test-model",
                top_p=1.5
            )


    def test_false_max_tokens(self):
        with self.assertRaises(ValidationError):
            ModelConfig(
                providers=Providers.OPENROUTER,
                model="test-model",
                max_tokens=0
            )


    def test_false_runtime_settings(self):
        with self.assertRaises(ValidationError):
            ModelConfig(
                providers=Providers.OPENROUTER,
                model="test-model",
                timeout=1.0
            )

        with self.assertRaises(ValidationError):
            ModelConfig(
                providers=Providers.OPENROUTER,
                model="test-model",
                max_retries=-1
            )


if __name__ == "__main__":
    unittest.main()