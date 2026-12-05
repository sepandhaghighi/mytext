# -*- coding: utf-8 -*-
"""mytext functions."""


from typing import Union, Dict, Any, Optional
from memor import Prompt, PromptTemplate
from .errors import MyTextValidationError
from .providers import _call_provider
from .params import Mode, Tone, Provider
from .params import DEFAULT_MODELS
from .params import INSTRUCTIONS, TONE_HINTS, GENERAL_RULES, PROMPT_TEMPLATE
from .params import INVALID_TEXT_ERROR, INVALID_AUTH_ERROR, INVALID_MODE_ERROR
from .params import INVALID_TONE_ERROR, INVALID_PROVIDER_ERROR
from .params import INVALID_MODEL_ERROR
from .params import MISSING_PROVIDER_KEYS_ERROR, PROVIDER_REQUIRED_KEYS


def _build_instruction(mode: Mode, tone: Tone) -> str:
    """
    Retrieve and format the instruction template for the given mode.

    :param mode: mode
    :param tone: tone
    """
    template = INSTRUCTIONS.get(mode, INSTRUCTIONS[Mode.POLISH])
    tone_hint = TONE_HINTS.get(tone, "")
    return template.format(tone_hint=tone_hint)


def _clean_output(text: str) -> str:
    """
    Remove unexpected tags from the output text.
    
    :param text: output text
    """
    return text.replace("<user_text>", "").replace("</user_text>", "").strip()


def _validate_provider_auth(provider: Provider, auth: Dict[str, str]) -> None:
    """
    Validate provider credentials.

    :param provider: API provider
    :param auth: authentication parameters
    """
    required = PROVIDER_REQUIRED_KEYS[provider]
    required_backtick = list(map(lambda item: "`{item}`".format(item=item), required))
    if any(key not in auth for key in required):
        raise MyTextValidationError(
            MISSING_PROVIDER_KEYS_ERROR.format(
                provider=provider.value.upper(),
                keys=", ".join(required_backtick)))


def _validate_mytext_input(
        auth: Any,
        provider: Any,
        model: Any) -> None:
    """
    Validate MyText initialization inputs.

    :param auth: authentication parameters
    :param provider: API provider
    :param model: LLM model
    """
    if not isinstance(auth, dict):
        raise MyTextValidationError(INVALID_AUTH_ERROR)

    if not isinstance(provider, Provider):
        raise MyTextValidationError(INVALID_PROVIDER_ERROR)

    if model is not None and not isinstance(model, str):
        raise MyTextValidationError(INVALID_MODEL_ERROR)

    _validate_provider_auth(provider=provider, auth=auth)


def _validate_run_input(
        text: Any,
        mode: Any,
        tone: Any) -> None:
    """
    Validate MyText run inputs.

    :param text: user text
    :param mode: mode
    :param tone: tone
    """
    if not isinstance(text, str) or not text.strip():
        raise MyTextValidationError(INVALID_TEXT_ERROR)

    if not isinstance(mode, Mode):
        raise MyTextValidationError(INVALID_MODE_ERROR)

    if not isinstance(tone, Tone):
        raise MyTextValidationError(INVALID_TONE_ERROR)
