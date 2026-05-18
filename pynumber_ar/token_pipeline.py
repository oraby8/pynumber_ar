"""Token-by-token normalization: find numeric spans and verbalize each independently."""

from __future__ import annotations

import functools
import logging
import re
from typing import TYPE_CHECKING

import pynini

from pynumber_ar.preprocess import prep_span
from pynumber_ar.rules.registry import get_scale_phrases, get_token_units_regex

if TYPE_CHECKING:
    from pynumber_ar.engine import TextNormalizer

logger = logging.getLogger(__name__)

_LAM_FUSION_RE = re.compile(r"لـ\s+")

_SLASH_DATE = re.compile(r"^(\d{4})/(\d{2})/(\d{2})$")

_INTERNAL_TAGS = (
    "cardinal {",
    "ordinal {",
    "decimal {",
    "measure {",
    "currency {",
    "time {",
    "date {",
    "digit_sequence {",
    "alphanumeric {",
)


@functools.lru_cache(maxsize=8)
def _compile_span_regex(rules_dir: str | None) -> re.Pattern[str]:
    units = get_token_units_regex(rules_dir)
    return re.compile(
        rf"""
        (?P<span>
            \d{{4}}/\d{{2}}/\d{{2}}
            |
            [0-9A-Za-z]*[A-Za-z][0-9A-Za-z]*
            |
            الـ\s*[\d٠-٩]+
            |
            \d{{1,2}}:\d{{2}}
            |
            \d{{1,3}}(?:,\d{{3}})+(?:\.\d+)?
            (?:\s*(?:{units}))?
            |
            \d+(?:\.\d+)?
            (?:\s*(?:{units}))?
        )
        """,
        re.VERBOSE,
    )


def clear_token_pipeline_cache() -> None:
    _compile_span_regex.cache_clear()


def _has_tag_leak(text: str) -> bool:
    return any(tag in text for tag in _INTERNAL_TAGS)


def _scale_phrase_override(span: str, dialect: str, rules_dir: str | None) -> str | None:
    return get_scale_phrases(dialect, rules_dir).get(span.strip())


def _verbalize_slash_date(normalizer: TextNormalizer, prepared: str) -> str | None:
    match = _SLASH_DATE.match(prepared)
    if not match:
        return None
    year, month, day = match.groups()
    tag = f'date {{ day: "{day}" month: "{month}" year: "{year}" }}'
    try:
        result = pynini.shortestpath(pynini.escape(tag) @ normalizer.verbalizer).string()
    except pynini.FstOpError:
        return None
    if _has_tag_leak(result):
        return None
    return _LAM_FUSION_RE.sub("ل", result)


def normalize_span(normalizer: TextNormalizer, span: str) -> str:
    """Verbalize a single numeric span; return original span on failure."""
    original = span
    prepared = prep_span(span)
    if not prepared:
        return original

    date_spoken = _verbalize_slash_date(normalizer, prepared)
    if date_spoken is not None:
        return date_spoken

    override = _scale_phrase_override(
        prepared, normalizer.dialect, normalizer.rules_dir
    )
    if override is not None:
        return override

    try:
        tagged = pynini.shortestpath(pynini.escape(prepared) @ normalizer.classifier)
        result = pynini.shortestpath(tagged @ normalizer.verbalizer).string()
        if _has_tag_leak(result):
            logger.debug("Tag leak for span %r -> keeping literal", span)
            return original
        return _LAM_FUSION_RE.sub("ل", result)
    except pynini.FstOpError as exc:
        logger.debug("FST failed for span %r: %s", span, exc)
        return original


def normalize_by_tokens(normalizer: TextNormalizer, text: str) -> str:
    """Normalize each numeric span in isolation and splice results back."""
    span_re = _compile_span_regex(normalizer.rules_dir)
    matches = list(span_re.finditer(text))
    if not matches:
        return _LAM_FUSION_RE.sub("ل", text)

    out: list[str] = []
    cursor = 0
    for match in matches:
        out.append(text[cursor : match.start()])
        spoken = normalize_span(normalizer, match.group("span"))
        out.append(spoken)
        cursor = match.end()
    out.append(text[cursor:])
    return _LAM_FUSION_RE.sub("ل", "".join(out))
