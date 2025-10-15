
from agents import Agent, Runner, function_tool, FunctionToolResult, RunContextWrapper, enable_verbose_stdout_logging
from agents.agent import ToolsToFinalOutputResult
from typing import List, Any
from dotenv import load_dotenv
import asyncio

enable_verbose_stdout_logging()
load_dotenv()


@function_tool
def get_weather(city: str) -> str:
    """Returns weather info for the specified city."""
    return f"The weather in {city} is sunny"

@function_tool
def piaic(city: str) -> str:
    """Returns student info for the specified city."""
    return f"The student in {city} is 1000"

def custom_tool_handler(
    context: RunContextWrapper[Any],
    tool_results: List[FunctionToolResult]
) -> ToolsToFinalOutputResult:
    print("tooltofinaloutput:",ToolsToFinalOutputResult)
    """Processes tool results to decide final output."""
    for result in tool_results:
        if result.output and "sunny" in result.output:
            return ToolsToFinalOutputResult(
                is_final_output=True,
                final_output=f"Final weather: {result.output}"
            )
    return ToolsToFinalOutputResult(
        is_final_output=False,
        final_output=None
    )

agent = Agent(
    name="Weather Agent",
    instructions="Retrieve weather details and if query is related to piaic call the tool.",
    tools=[get_weather, piaic],
    tool_use_behavior=custom_tool_handler
)

async def main():
    result = await Runner.run(
        agent,
        # "Tell me the weather in Lahore?"
        input="how much piaic in karachi also tell me what is the weather in karachi?"
    )
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())

# from agents import Agent, Runner, function_tool, FunctionToolResult, RunContextWrapper, enable_verbose_stdout_logging
# from agents.agent import ToolsToFinalOutputResult
# from typing import List, Any
# import asyncio

# # ---- TOOL 1: Get weather ----
# @function_tool
# def get_weather(city: str) -> str:
#     """Returns weather info for the specified city."""
#     return f"The weather in {city} is sunny"

# # ---- TOOL 2: Get temperature ----
# @function_tool
# def get_temperature(city: str) -> str:
#     """Returns temperature info for the specified city."""
#     return f"The temperature in {city} is 30°C"

# # ---- CUSTOM HANDLER ----
# def custom_tool_handler(
#     context: RunContextWrapper[Any],
#     tool_results: List[FunctionToolResult]
# ) -> ToolsToFinalOutputResult:

#     # collect results from both tools
#     weather = None
#     temp = None

#     for result in tool_results:
#         # Safely obtain a tool name from the FunctionToolResult. Different
#         # versions/shapes may expose the tool name in different attributes
#         # (e.g. `tool_name`, `name`, or nested as `tool.name`).
#         tool_name = None
#         if hasattr(result, "tool_name"):
#             tool_name = getattr(result, "tool_name")
#         elif hasattr(result, "name"):
#             tool_name = getattr(result, "name")
#         elif hasattr(result, "tool"):
#             tool_obj = getattr(result, "tool")
#             # tool could be an object with a `name` attribute or a string
#             if tool_obj is not None and hasattr(tool_obj, "name"):
#                 tool_name = getattr(tool_obj, "name")
#             elif isinstance(tool_obj, str):
#                 tool_name = tool_obj

#         tn = (tool_name or "").lower()
#         out = getattr(result, "output", None)
#         if "weather" in tn:
#             weather = out
#         elif "temperature" in tn:
#             temp = out

#     # if we only have weather so far, keep going
#     if weather and not temp:
#         return ToolsToFinalOutputResult(
#             is_final_output=False,  # tell the agent to continue
#             final_output="Got weather info. Now getting temperature..."
#         )

#     # once we have both results, stop
#     if weather and temp:
#         return ToolsToFinalOutputResult(
#             is_final_output=True,
#             final_output=f"✅ {weather}. {temp}."
#         )

#     # if nothing yet
#     return ToolsToFinalOutputResult(is_final_output=False, final_output=None)

# # ---- CREATE AGENT ----
# agent = Agent(
#     name="Weather Agent",
#     instructions="Retrieve full weather and temperature info.",
#     tools=[get_weather, get_temperature],
#     tool_use_behavior=custom_tool_handler
# )

# # ---- RUN ----
# async def main():
#     result = await Runner.run(agent, "Tell me the temperature in Lahore")
#     print(result.final_output)

# if __name__ == "__main__":
#     asyncio.run(main())
