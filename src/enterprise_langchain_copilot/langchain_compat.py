"""Compatibility layer.

The project is designed to use LangChain. For offline smoke testing in environments
where LangChain is not installed, this file provides very small fallback objects.
When LangChain is installed, the real classes are used.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, Iterable, List

try:  # real LangChain path
    from langchain_core.documents import Document  # type: ignore
    from langchain_core.prompts import ChatPromptTemplate  # type: ignore
    from langchain_core.output_parsers import StrOutputParser  # type: ignore
    from langchain_core.runnables import RunnableLambda  # type: ignore
    from langchain_core.tools import tool  # type: ignore
    LANGCHAIN_AVAILABLE = True
except Exception:  # lightweight fallback for local smoke tests
    LANGCHAIN_AVAILABLE = False

    @dataclass
    class Document:
        page_content: str
        metadata: Dict[str, Any] = field(default_factory=dict)

    class _PromptValue:
        def __init__(self, text: str):
            self.text = text
        def to_string(self) -> str:
            return self.text

    class ChatPromptTemplate:
        def __init__(self, template: str):
            self.template = template
        @classmethod
        def from_template(cls, template: str):
            return cls(template)
        def format_prompt(self, **kwargs):
            return _PromptValue(self.template.format(**kwargs))
        def invoke(self, inputs: Dict[str, Any]):
            return self.format_prompt(**inputs)

    class StrOutputParser:
        def invoke(self, value: Any):
            return str(value)

    class RunnableLambda:
        def __init__(self, func: Callable[[Any], Any]):
            self.func = func
        def invoke(self, value: Any):
            return self.func(value)

    def tool(func=None, *args, **kwargs):
        def decorate(f):
            f.name = getattr(f, "__name__", "tool")
            f.description = f.__doc__ or ""
            return f
        if func is None:
            return decorate
        return decorate(func)
