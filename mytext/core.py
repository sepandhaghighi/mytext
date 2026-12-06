# -*- coding: utf-8 -*-
"""mytext core."""

from typing import Union, Dict, Optional
from memor import Prompt, PromptTemplate
from .providers import _call_provider
from .functions import (
    _build_instruction,
    _clean_output,
    _validate_mytext_inputs,
    _validate_run_inputs
)
from .params import Mode, Tone, Provider
from .params import DEFAULT_MODELS
from .params import GENERAL_RULES, PROMPT_TEMPLATE


class MyText:
    """MyText core class."""

    def __init__(
            self,
            auth: dict,
            provider: Provider = Provider.AI_STUDIO,
            model: Optional[str] = None):
        """
        Initialize MyText.

        :param auth: authentication parameters
        :param provider: API provider
        :param model: LLM model
        """
        _validate_mytext_inputs(
            auth=auth,
            provider=provider,
            model=model
        )

        self._auth = auth
        self._provider = provider
        self._model = model or DEFAULT_MODELS[provider]
    
    @property
    def auth(self) -> dict:
        """Get authentication parameters."""
        return self._auth.copy()

    @property
    def provider(self) -> Provider:
        """Get API provider."""
        return self._provider

    @property
    def model(self) -> str:
        """Get LLM model."""
        return self._model

    def run(
            self,
            text: str,
            mode: Mode = Mode.POLISH,
            tone: Tone = Tone.PRESERVE) -> Dict[str, Union[bool, str]]:
        """
        Run mytext.

        :param text: user text
        :param mode: mode
        :param tone: tone
        """
        _validate_run_inputs(
            text=text,
            mode=mode,
            tone=tone
        )

        instruction_str = _build_instruction(mode, tone)
        template = PromptTemplate(
            content=PROMPT_TEMPLATE,
            custom_map={
                "general_rules": GENERAL_RULES,
                "instruction": instruction_str
            }
        )
        prompt = Prompt(message=text, template=template)

        result = _call_provider(
            provider=self._provider,
            prompt=prompt,
            auth=self._auth,
            model=self._model
        )

        if result.get("status"):
            result["message"] = _clean_output(result["message"])

        return result


def run_mytext(
        text: str,
        auth: dict,
        mode: Mode = Mode.POLISH,
        tone: Tone = Tone.PRESERVE,
        provider: Provider = Provider.AI_STUDIO,
        model: Optional[str] = None) -> Dict[str, Union[bool, str]]:
    """
    Run mytext.

    :param text: user text
    :param auth: authentication parameters
    :param mode: mode
    :param tone: tone
    :param provider: API provider
    :param model: LLM model
    """
    try:
        mytext = MyText(
            auth=auth,
            provider=provider,
            model=model
        )
        return mytext.run(
            text=text,
            mode=mode,
            tone=tone
        )
    except Exception as e:
        return {
            "status": False,
            "message": str(e),
            "model": "unknown"
        }
