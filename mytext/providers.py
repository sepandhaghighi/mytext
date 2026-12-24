# -*- coding: utf-8 -*-
"""mytext providers."""

import time
import requests
from typing import Union, Dict
from memor import Prompt, RenderFormat
from .errors import MyTextProviderError
from .params import Provider
from .params import AI_STUDIO_API_URL, AI_STUDIO_HEADERS
from .params import CLOUDFLARE_API_URL, CLOUDFLARE_HEADERS
from .params import OPENROUTER_API_URL, OPENROUTER_HEADERS
from .params import CEREBRAS_API_URL, CEREBRAS_HEADERS
from .params import GROQ_API_URL, GROQ_HEADERS
from .params import NVIDIA_API_URL, NVIDIA_HEADERS


def _post_json(
        session: requests.sessions.Session,
        url: str,
        headers: dict,
        payload: dict,
        timeout: float) -> dict:
    """
    Send a POST request with a JSON payload and return the decoded response.

    :param session: requests session used to perform the HTTP request
    :param url: target API endpoint URL
    :param headers: HTTP headers to include in the request
    :param payload: JSON-serializable payload sent in the request body
    :param timeout: API timeout
    """
    response = session.post(
        url,
        headers=headers,
        json=payload,
        timeout=timeout
    )
    if response.status_code not in (200, 201):
        raise MyTextProviderError(
            "Status Code: {status_code}\n\nContent:\n{content}".format(
                status_code=response.status_code,
                content=response.text))
    return response.json()


def _call_openai_compatible(
        prompt: Prompt,
        auth: Dict[str, str],
        model: str,
        timeout: float,
        url: str,
        headers: dict) -> Dict[str, Union[bool, str]]:
    """
    Call an OpenAI-compatible chat completions API and return the response.

    :param prompt: user prompt
    :param auth: authentication parameters
    :param model: model
    :param timeout: API timeout
    :param url: target API endpoint URL
    :param headers: HTTP headers template
    """
    payload = {
        "model": model,
        "messages": [prompt.render(RenderFormat.OPENAI)],
    }
    request_headers = headers.copy()
    request_headers["Authorization"] = request_headers["Authorization"].format(api_key=auth["api_key"])
    with requests.Session() as session:
        response_data = _post_json(
            session=session,
            url=url,
            headers=request_headers,
            payload=payload,
            timeout=timeout)
        return {
            "status": True,
            "message": response_data["choices"][0]["message"]["content"],
            "model": model,
        }

def _call_ai_studio(
        prompt: Prompt,
        auth: Dict[str, str],
        model: str,
        timeout: float) -> Dict[str, Union[bool, str]]:
    """
    Call AI Studio API and return the response.

    :param prompt: user prompt
    :param auth: authentication parameters
    :param model: model
    :param timeout: API timeout
    """
    data = dict()
    data.update({"contents": prompt.render(RenderFormat.AI_STUDIO)})
    api_url = AI_STUDIO_API_URL.format(
        api_key=auth["api_key"],
        model=model)
    with requests.Session() as session:
        response_data = _post_json(
            session=session,
            url=api_url,
            headers=AI_STUDIO_HEADERS,
            payload=data,
            timeout=timeout)
        return {
            "status": True,
            "message": response_data['candidates'][0]['content']['parts'][0]['text'],
            "model": model
        }


def _call_cloudflare(
        prompt: Prompt,
        auth: Dict[str, str],
        model: str,
        timeout: float) -> Dict[str, Union[bool, str]]:
    """
    Call Cloudflare API and return the response.

    :param prompt: user prompt
    :param auth: authentication parameters
    :param model: model
    :param timeout: API timeout
    """
    data = dict()
    data["messages"] = [prompt.render(RenderFormat.OPENAI)]
    api_url = CLOUDFLARE_API_URL.format(
        account_id=auth["account_id"],
        model=model)
    headers = CLOUDFLARE_HEADERS.copy()
    headers["Authorization"] = headers["Authorization"].format(api_key=auth["api_key"])
    with requests.Session() as session:
        response_data = _post_json(session=session, url=api_url, headers=headers, payload=data, timeout=timeout)
        result = response_data["result"]
        if "choices" in result.keys():
            message = result["choices"][0]["message"]["content"]
        else:
            message = result["response"]
        return {
            "status": True,
            "message": message,
            "model": model
        }


def _call_openrouter(
        prompt: Prompt,
        auth: Dict[str, str],
        model: str,
        timeout: float) -> Dict[str, Union[bool, str]]:
    """
    Call OpenRouter API and return the response.

    :param prompt: user prompt
    :param auth: authentication parameters
    :param model: model
    :param timeout: API timeout
    """
    data = {
        "model": model,
        "messages": [prompt.render(RenderFormat.OPENAI)]
    }
    headers = OPENROUTER_HEADERS.copy()
    headers["Authorization"] = headers["Authorization"].format(api_key=auth["api_key"])
    with requests.Session() as session:
        response_data = _post_json(
            session=session,
            url=OPENROUTER_API_URL,
            headers=headers,
            payload=data,
            timeout=timeout)
        message_text = response_data["choices"][0]["message"]["content"]
        return {
            "status": True,
            "message": message_text,
            "model": model
        }


def _call_cerebras(
        prompt: Prompt,
        auth: Dict[str, str],
        model: str,
        timeout: float) -> Dict[str, Union[bool, str]]:
    """
    Call Cerebras API and return the response.

    :param prompt: user prompt
    :param auth: authentication parameters
    :param model: model
    :param timeout: API timeout
    """
    data = dict()
    data["messages"] = [prompt.render(RenderFormat.OPENAI)]
    headers = CEREBRAS_HEADERS.copy()
    headers["Authorization"] = headers["Authorization"].format(api_key=auth["api_key"])
    payload = {
        "model": model,
        "messages": data["messages"]
    }
    with requests.Session() as session:
        response_data = _post_json(
            session=session,
            url=CEREBRAS_API_URL,
            headers=headers,
            payload=payload,
            timeout=timeout)
        return {
            "status": True,
            "message": response_data["choices"][0]["message"]["content"],
            "model": model
        }


def _call_groq(
        prompt: Prompt,
        auth: Dict[str, str],
        model: str,
        timeout: float) -> Dict[str, Union[bool, str]]:
    """
    Call Groq API and return the response.

    :param prompt: user prompt
    :param auth: authentication parameters
    :param model: model
    :param timeout: API timeout
    """
    data = dict()
    data["messages"] = [prompt.render(RenderFormat.OPENAI)]
    data["model"] = model
    headers = GROQ_HEADERS.copy()
    headers["Authorization"] = headers["Authorization"].format(api_key=auth["api_key"])
    with requests.Session() as session:
        response_data = _post_json(session=session, url=GROQ_API_URL, headers=headers, payload=data, timeout=timeout)
        return {
            "status": True,
            "message": response_data["choices"][0]["message"]["content"],
            "model": model
        }


def _call_nvidia(
        prompt: Prompt,
        auth: Dict[str, str],
        model: str,
        timeout: float) -> Dict[str, Union[bool, str]]:
    """
    Call NVIDIA NIM API and return the response.

    :param prompt: user prompt
    :param auth: authentication parameters
    :param model: model
    :param timeout: API timeout
    """
    data = {
        "messages": [prompt.render(RenderFormat.OPENAI)],
        "model": model
    }
    headers = NVIDIA_HEADERS.copy()
    headers["Authorization"] = headers["Authorization"].format(api_key=auth["api_key"])
    with requests.Session() as session:
        response_data = _post_json(session=session, url=NVIDIA_API_URL, headers=headers, payload=data, timeout=timeout)
        return {
            "status": True,
            "message": response_data["choices"][0]["message"]["content"],
            "model": model
        }


PROVIDER_MAP = {
    Provider.AI_STUDIO: _call_ai_studio,
    Provider.CLOUDFLARE: _call_cloudflare,
    Provider.OPENROUTER: _call_openrouter,
    Provider.CEREBRAS: _call_cerebras,
    Provider.GROQ: _call_groq,
    Provider.NVIDIA: _call_nvidia,
}
