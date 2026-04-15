"""Document ingestion pipeline."""

from pydantic import BaseModel, Field
from typing import Literal

class ChunkDoc(BaseModel):
    chunk_id: str
    source_type: Literal["local_help", "sidefx_html"]

    url: str | None = None
    local_path: str | None = None
    houdini_version: str
    build: str | None = None

    doc_type: Literal[
        "node", "parameter", "guide", "python_api", "vex", "hscript", "expression", "reference", "other"
    ]

    title: str
    section_path: list[str] = Field(default_factory=list)

    node_name: str | None = None
    node_context: str | None = None
    parameter_name: str | None = None

    language: str = "en"
    code_langs: list[str] = Field(default_factory=list)
    content: str
    content_hash: str