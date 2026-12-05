
# -*- coding: utf-8 -*-

import pytest
from mytext import MyText, Mode, Tone, Provider
from mytext.errors import MyTextValidationError


def test_mytext_initialization():
    mytext = MyText(
        auth={"api_key": "KEY"},
        provider=Provider.AI_STUDIO
    )

    assert mytext._auth == {"api_key": "KEY"}
    assert mytext._provider == Provider.AI_STUDIO


def test_mytext_run():
    mytext = MyText(
        auth={"api_key": "KEY"},
        provider=Provider.AI_STUDIO
    )

    assert mytext._model is not None


def test_mytext_invalid_text():
    mytext = MyText(auth={"api_key": "KEY"})

    with pytest.raises(MyTextValidationError):
        mytext.run(text=" ")


def test_mytext_invalid_mode():
    mytext = MyText(auth={"api_key": "KEY"})

    with pytest.raises(MyTextValidationError):
        mytext.run(text="hello", mode="wrong")


def test_mytext_invalid_tone():
    mytext = MyText(auth={"api_key": "KEY"})

    with pytest.raises(MyTextValidationError):
        mytext.run(text="hello", tone="wrong")


def test_mytext_missing_auth():
    with pytest.raises(MyTextValidationError):
        MyText(auth={})
