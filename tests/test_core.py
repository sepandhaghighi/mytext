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


def test_mytext_auth_initialization_copies_input():
    auth = {"api_key": "KEY"}
    mytext = MyText(auth=auth)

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


@patch("mytext.core.time.sleep")
def test_mytext_provider_retry_success(mock_sleep):
    mytext = MyText(auth={"api_key": "KEY"})

    provider = patch(
        "mytext.core.PROVIDER_MAP",
        {
            Provider.AI_STUDIO: lambda **kwargs: (
                {"message": "OK"}
            )
        }
    )

    with provider:
        result = mytext._call_provider(prompt=None)

    assert result == "OK"
    assert mytext.attempts == 1
    assert mytext.errors == []
    assert mytext.successful
    assert mytext.response_time >= 0


@patch("mytext.core.time.sleep")
def test_mytext_provider_retry_after_failure(mock_sleep):
    mytext = MyText(auth={"api_key": "KEY"})
    attempts = iter([
        RuntimeError("First error"),
        RuntimeError("Second error"),
        None
    ])

    def mock_provider(**kwargs):
        error = next(attempts)
        if error:
            raise error
        return {"message": "OK"}

    with patch(
        "mytext.core.PROVIDER_MAP",
        {Provider.AI_STUDIO: mock_provider}
    ):
        result = mytext._call_provider(prompt=None)

    assert result == "OK"
    assert mytext.attempts == 3
    assert mytext.errors == ["First error", "Second error"]
    assert mytext.successful
    assert mytext.response_time >= 0
    assert mock_sleep.call_count == 2


@patch("mytext.core.time.sleep")
def test_mytext_provider_all_attempts_failed(mock_sleep):
    mytext = MyText(auth={"api_key": "KEY"})

    def mock_provider(**kwargs):
        raise RuntimeError("Connection error")

    with patch(
        "mytext.core.PROVIDER_MAP",
        {Provider.AI_STUDIO: mock_provider}
    ):
        with pytest.raises(
            MyTextProviderError,
            match="AI-STUDIO provider failed after 4 attempts."
        ):
            mytext._call_provider(prompt=None)

    assert mytext.attempts == 4
    assert mytext.errors == [
        "Connection error",
        "Connection error",
        "Connection error",
        "Connection error"
    ]
    assert not mytext.successful
    assert mytext.response_time >= 0
    assert mock_sleep.call_count == 3


def test_mytext_errors_property_returns_copy():
    mytext = MyText(auth={"api_key": "KEY"})
    mytext._errors = ["Connection error"]

    errors = mytext.errors
    errors.append("Another error")

    assert mytext.errors == ["Connection error"]
