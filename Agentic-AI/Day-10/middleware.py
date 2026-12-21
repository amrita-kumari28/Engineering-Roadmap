import json
import logging

import json
import logging

from pydantic import ValidationError

from langchain.agents.middleware import wrap_tool_call

from langchain_core.messages import ToolMessage


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


@wrap_tool_call
def log_tool_execution(request, handler):

    tool_name = request.tool_call["name"]

    logger.info("Executing tool: %s", tool_name)

    result = handler(request)

    logger.info("Tool execution finished: %s", tool_name)

    return result


@wrap_tool_call
def handle_tool_errors(request, handler):

    try:

        return handler(request)

    except ValidationError:

        logger.warning("Invalid tool arguments")

        error = {
            "success": False,
            "error": {
                "code": "INVALID_ARGUMENTS",
                "message": "Correct the tool arguments."
            }
        }

    except Exception:

        logger.exception("Unexpected tool execution failure")

        error = {
            "success": False,
            "error": {
                "code": "TOOL_EXECUTION_ERROR",
                "message": "The requested tool could not execute."
            }
        }

    return ToolMessage(
        content=json.dumps(error),
        tool_call_id=request.tool_call["id"],
        status="error"
    )