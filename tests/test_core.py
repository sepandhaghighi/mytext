# -*- coding: utf-8 -*-

import pytest
from mytext import MyText, Mode, Tone, Provider
from mytext.errors import MyTextValidationError


def test_mytext_initialization():
    mytext = MyText(
        text="hello",
        auth={"api_key": "KEY"},
        mode=Mode.PARAPHRASE,
        tone=Tone.NEUTRAL,
        provider=Provider.AI_STUDIO
    )

    assert mytext.text == "hello"
    assert mytext.auth == {"api_key": "KEY"}
    assert mytext.mode == Mode.PARAPHRASE
    assert mytext.tone == Tone.NEUTRAL
    assert mytext.provider == Provider.AI_STUDIO


def test_mytext_invalid_text():
    with pytest.raises(MyTextValidationError):
        MyText(text=" ", auth={"api_key": "KEY"})


def test_mytext_missing_auth():
    with pytest.raises(MyTextValidationError):
        MyText(text="hello", auth={})
