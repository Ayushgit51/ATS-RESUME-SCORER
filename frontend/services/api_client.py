from typing import Any, Dict, List

import requests
import streamlit as st


DEFAULT_BACKEND_URL = "http://localhost:8000"


def _backend_url() -> str:
    try:
        return st.secrets["backend"]["url"]
    except (KeyError, FileNotFoundError):
        return DEFAULT_BACKEND_URL


def _auth_headers(access_token: str) -> Dict[str, str]:
    return {"Authorization": f"Bearer {access_token}"}


def _request_with_optional_prefix(method, endpoint: str, **kwargs):
    """Try /api/v1 first, then fall back to root endpoints if the backend is mounted without the prefix."""
    base = _backend_url().rstrip('/')
    prefixes = ['/api/v1', '']
    last_error = None

    for prefix in prefixes:
        url = f"{base}{prefix}{endpoint}"
        try:
            response = method(url, **kwargs)
        except requests.RequestException as exc:
            last_error = exc
            continue

        if response.status_code == 404:
            last_error = requests.HTTPError(f'404 Client Error: Not Found for url: {url}', response=response)
            continue

        response.raise_for_status()
        return response

    if last_error is not None:
        raise last_error

    raise requests.RequestException('No backend URL could be reached')


def health_check() -> Dict[str, Any]:
    response = _request_with_optional_prefix(requests.get, '/health', timeout=10)
    return response.json()


def analyze_resume(
    resume_file,
    access_token: str,
    job_description: str = "",
) -> Dict[str, Any]:
    files = {
        "resume": (resume_file.name, resume_file.getvalue(), resume_file.type),
    }
    data = {"job_description": job_description}
    response = _request_with_optional_prefix(
        requests.post,
        '/analyze-resume',
        files=files,
        data=data,
        headers=_auth_headers(access_token),
        timeout=180,
    )
    return response.json()


def get_history(access_token: str) -> List[Dict[str, Any]]:
    response = _request_with_optional_prefix(
        requests.get,
        '/history',
        headers=_auth_headers(access_token),
        timeout=30,
    )
    return response.json()


def delete_history_entry(analysis_id: str, access_token: str) -> None:
    response = _request_with_optional_prefix(
        requests.delete,
        f'/history/{analysis_id}',
        headers=_auth_headers(access_token),
        timeout=30,
    )


def generate_pdf(analysis_data: Dict[str, Any], access_token: str) -> Dict[str, Any]:
    response = _request_with_optional_prefix(
        requests.post,
        '/generate-pdf',
        json=analysis_data,
        headers=_auth_headers(access_token),
        timeout=60,
    )
    content_type = response.headers.get('Content-Type', '')
    return {'content': response.content, 'content_type': content_type}


def get_history_pdf(analysis_id: str, access_token: str) -> bytes:
    response = _request_with_optional_prefix(
        requests.get,
        f'/history/{analysis_id}/pdf',
        headers=_auth_headers(access_token),
        timeout=60,
    )
    return response.content