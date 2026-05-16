from langchain_core.output_parsers import BaseOutputParser
from markdown_it import MarkdownIt
from typing import override


class CodeBlockOutputParser(BaseOutputParser):
    def __init__(self, language: str, index: int = -1) -> None:
        super().__init__()
        self._markdown = MarkdownIt()
        self._language: str = language
        self._index: int = index

    def parse(self, text: str) -> str | None:
        tokens = self._markdown.parse(text)
        code_blocks = [
            tok.content
            for tok in tokens
            if tok.type == "fence" and tok.info.strip() == self._language
        ]

        return code_blocks[self._index] if code_blocks else None

    @override
    def get_format_instructions(self) -> str:
        return f"""The output must be a code block using the "{self._language}" language.

Format:
```{self._language}
{{content}}
```
"""
