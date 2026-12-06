# -*- coding: utf-8 -*-

import pytest
from unittest.mock import patch
from mytext import MyText, Mode, Tone, Provider
from mytext import MyTextValidationError, MyTextProviderError


def test_mytext_initialization():
    mytext = MyText(
        auth={"api_key": "KEY"},
        provider=Provider.AI_STUDIO
    )

    assert mytext._auth == {"api_key": "KEY"}
    assert mytext._provider == Provider.AI_STUDIO


def test_mytext_default_model():
    mytext = MyText(
        auth={"api_key": "KEY"},
        provider=Provider.AI_STUDIO
    )

    assert mytext._model is not None


def test_mytext_read_only_properties():
    mytext = MyText(
        auth={"api_key": "KEY"},
        provider=Provider.GROQ,
        model="custom-model"
    )

    assert mytext.auth == {"api_key": "KEY"}
    assert mytext.provider == Provider.GROQ
    assert mytext.model == "custom-model"


def test_mytext_properties_are_read_only():
    mytext = MyText(auth={"api_key": "KEY"})

    with pytest.raises(AttributeError):
        mytext.auth = {"api_key": "NEW_KEY"}

    with pytest.raises(AttributeError):
        mytext.provider = Provider.GROQ

    with pytest.raises(AttributeError):
        mytext.model = "new-model"


def test_mytext_auth_property_returns_copy():
    mytext = MyText(auth={"api_key": "KEY"})

    auth = mytext.auth
    auth["api_key"] = "NEW_KEY"

    assert mytext.auth == {"api_key": "KEY"}


def test_mytext_invalid_text():
    mytext = MyText(auth={"api_key": "KEY"})

    with pytest.raises(MyTextValidationError, match="`text` must be a non-empty string."):
        mytext.run(text=" ")


def test_mytext_invalid_mode():
    mytext = MyText(auth={"api_key": "KEY"})

    with pytest.raises(MyTextValidationError, match="`mode` must be an instance of Mode enum."):
        mytext.run(text="hello", mode="wrong")


def test_mytext_invalid_tone():
    mytext = MyText(auth={"api_key": "KEY"})

    with pytest.raises(MyTextValidationError, match="`tone` must be an instance of Tone enum."):
        mytext.run(text="hello", tone="wrong")


def test_mytext_missing_auth():
    with pytest.raises(MyTextValidationError, match="`AI-STUDIO` provider requires keys: `api_key`"):
        MyText(auth={})


@patch("mytext.core.MyText._call_provider")
def test_mytext_run_success(mock_call):
    mock_call.return_value = "<user_text>Hello world</user_text>"

    mytext = MyText(auth={"api_key": "KEY"})

    result = mytext.run(text="hello")

    assert result == "Hello world"
    assert isinstance(result, str)


@patch("mytext.core.MyText._call_provider")
def test_mytext_provider_failure(mock_call):
    mock_call.side_effect = MyTextProviderError("Provider error")

    mytext = MyText(auth={"api_key": "KEY"})

    with pytest.raises(MyTextProviderError, match="Provider error"):
        mytext.run(text="hello")
