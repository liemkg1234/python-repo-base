import json
from typing import Any, Callable, Dict

from agno.tools.function import ToolResult
from toon import EncodeOptions, encode


async def toon_transform_hook(
        function_name: str,
        function_call: Callable,
        arguments: Dict[str, Any]
):
    result: ToolResult = await function_call(**arguments)

    try:
        data = json.loads(result.content)
    except json.JSONDecodeError:
        data = result.content

    # Encode with Toon
    options: EncodeOptions = {"indent": 1, "delimiter": ",", "lengthMarker": "#"}
    toon_str = encode(value=data, options=options)
    toon_result = {"response": toon_str}
    return toon_result
