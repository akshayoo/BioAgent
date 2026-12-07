import unittest
from src.bioagent_agent.models.enums import AgentStatus, ToolStatus
from src.bioagent_agent.models.agent_response import AgentResponse
from src.bioagent_agent.models.tools.tool_input import ToolInput
from src.bioagent_agent.models.tools.tool_call import ToolCall


class TestModels(unittest.TestCase):

    def test_agent_response_creation(self):
        response = AgentResponse(
            status = AgentStatus.COMPLETED,
            message = "Agent Response is completed"
        )

        self.assertEqual(response.status, AgentStatus.COMPLETED)
        self.assertEqual(response.message, "Agent Response is completed")
        self.assertEqual(response.tool_calls, [])
        self.assertIsNone(response.error)


    def test_tool_call_creation(self):

        tool_input = ToolInput(
            files = ["/fastqc/files"],
            directories = [],
            parameters = {
                "threads": 20
            }
        )

        tool_call = ToolCall(
            tool_name = "fastqc",
            status = ToolStatus.COMPLETED,
            input = tool_input
        )

        self.assertEqual(tool_call.tool_name, "fastqc")
        self.assertEqual(tool_call.status, ToolStatus.COMPLETED)
        self.assertEqual(tool_call.input, tool_input)


if __name__ == "__main__":
    unittest.main()
