import anthropic
import pytest
from unittest.mock import patch, MagicMock


def test_basic_message():
    client = anthropic.Anthropic()
    message = client.messages.create(
        model="claude-opus-4-8",
        max_tokens=256,
        messages=[{"role": "user", "content": "Say hello in one sentence."}]
    )
    assert message.content[0].text is not None
    assert len(message.content[0].text) > 0


def test_rate_limit_retry():
    # This test currently FAILS — no retry logic in client.py yet
    from client import call_with_retry
    mock_error = anthropic.RateLimitError(
        message="rate limit exceeded",
        response=MagicMock(status_code=429),
        body={}
    )
    with patch('anthropic.Anthropic.messages') as mock_messages:
        mock_messages.create.side_effect = [mock_error, MagicMock(
            content=[MagicMock(text="Hello")]
        )]
        result = call_with_retry('Say hello')
        assert result == "Hello"
