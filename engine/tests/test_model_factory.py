from bioagent_agent.providers.config import ModelConfig
from bioagent_agent.providers.enum import Providers
from bioagent_agent.providers.factory import create_chat_model
import unittest
from unittest.mock import MagicMock, patch
from pydantic import ValidationError


class TestModelFactory(unittest.TestCase):

    def test_factory_creation(self):

        test_model_config = ModelConfig(
            providers=Providers.OPENROUTER,
            model="meta/muse-ember-1.1:free",
            temperature=0.3,
            top_p=0.8,
            max_tokens=1024,
            streaming=True,
            timeout=60.0,
            max_retries=2,
            provider_options={}
        )

        mock_model = MagicMock()

        with patch("langchain_openrouter.ChatOpenRouter") as np:
            np.return_value = mock_model

            model_select = create_chat_model(test_model_config)

        self.assertIs(model_select, mock_model)
        np.assert_called_once()

    def test_factory_creation_params(self):

        test_model_config = ModelConfig(
            providers=Providers.OPENROUTER,
            model="meta/muse-ember-1.1:free",
            temperature=0.3,
            top_p=0.8,
            max_tokens=1024,
            timeout=60.0,
            max_retries=2
        )

        mock_model = MagicMock()

        with patch("langchain_openrouter.ChatOpenRouter") as np:
            np.return_value = mock_model

            model_select = create_chat_model(test_model_config)

        self.assertIs(model_select, mock_model)
        np.assert_called_once_with(
            model="meta/muse-ember-1.1:free",
            temperature=0.3,
            top_p=0.8,
            max_tokens=1024,
            timeout=60.0,
            max_retries=2
        )

    def test_invalid_provider(self):

        with self.assertRaises(ValidationError):
            ModelConfig(
                providers="unsupported",
                model="some-model"
            )


    def test_empty_model_name(self):

        with self.assertRaises(ValidationError):
            ModelConfig(
                providers=Providers.OPENROUTER,
                model=""
            )

    def test_provider_initialization_failure(self):

        model_select = ModelConfig(
            providers=Providers.OPENROUTER,
            model="meta/muse-ember-1.1:free",
        )

        with patch("langchain_openrouter.ChatOpenRouter") as np:
            np.side_effect = RuntimeError("Model factory returned an error")

            with self.assertRaises(RuntimeError):
                create_chat_model(model_select)



if __name__ == "__main__":
    unittest.main()
        

        