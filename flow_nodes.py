"""KSTR Flow registration for this node pack.

KSTR Flow is a V3 schema node (`comfy_api.latest.io.ComfyNode`), while the rest
of this pack uses the V1 `NODE_CLASS_MAPPINGS` surface. ComfyUI's loader only
looks at `comfy_entrypoint` when a module has no `NODE_CLASS_MAPPINGS`, so the
V3 class is registered through the mappings directly. That is exactly what the
loader's own V3 branch does with the classes an extension returns, so the node
behaves identically either way.

The import is guarded: KSTR Flow needs Python 3.10+ and a ComfyUI new enough to
provide `comfy_api.latest`. On anything older the remaining KSTR nodes must keep
working, so a failure here only drops the Flow node.
"""

from __future__ import annotations

import logging
import sys

NODE_CLASS_MAPPINGS: dict[str, type] = {}
NODE_DISPLAY_NAME_MAPPINGS: dict[str, str] = {}

FLOW_IMPORT_ERROR: BaseException | None = None


def _load() -> None:
    global FLOW_IMPORT_ERROR

    if sys.version_info < (3, 10):
        FLOW_IMPORT_ERROR = RuntimeError("KSTR Flow requires Python 3.10+")
        return

    try:
        from .kstr_flow.comfy_node import KSTRFlowNode
    except Exception as exc:  # pragma: no cover - depends on the host ComfyUI
        FLOW_IMPORT_ERROR = exc
        return

    schema = KSTRFlowNode.GET_SCHEMA()
    NODE_CLASS_MAPPINGS[schema.node_id] = KSTRFlowNode
    if schema.display_name:
        NODE_DISPLAY_NAME_MAPPINGS[schema.node_id] = schema.display_name


_load()

if FLOW_IMPORT_ERROR is not None:
    logging.getLogger(__name__).warning(
        "KSTR Flow node unavailable, the other KSTR nodes still load: %s: %s",
        type(FLOW_IMPORT_ERROR).__name__,
        FLOW_IMPORT_ERROR,
    )

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "FLOW_IMPORT_ERROR"]
