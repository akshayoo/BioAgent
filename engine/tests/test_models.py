import json
import unittest
from src.bioagent_agent.models.tools import tool_call
from src.bioagent_agent.models.tools.tool_output import ToolOutput
from src.bioagent_agent.models.enums import AgentStatus, ToolStatus
from src.bioagent_agent.models.agent_response import AgentResponse
from src.bioagent_agent.models.tools.tool_input import ToolInput
from src.bioagent_agent.models.tools.tool_call import ToolCall
from pydantic import ValidationError
from typing import List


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


    def test_negative_agent_response(self):

        with self.assertRaises(ValidationError):
            AgentResponse(
                status="FLYING",
                message="This is the message"
            )

    
    def test_negative_toolcall_status(self):

        with self.assertRaises(ValidationError):
            ToolCall(
                tool_name = "fastqc",
                status = "COMPILING"
            )


    def test_whole_agent_response(self):

        tool_input_one = ToolInput(
            files = ["/fastqc/files"],
            directories = [],
            parameters = {
                "threads": 20
            }
        )

        tool_input_two = ToolInput(
            files = ["/samtools/files"],
            directories = ["/fastqs"],
            parameters = {
                "threads": 22
            }
        )


        tool_output_one = ToolOutput(
            files = ["/fastqc/out"],
            directories = ["/out"],
            metrics = {
                "files_completed" : 12
            },
            metadata = {
                "finished_on" : "20 May 2026"
            }
        )

        tool_output_two = ToolOutput(
            files = ["/samtools/out"],
            directories = ["/out"],
            metrics = {
                "files_completed" : 14
            },
            metadata = {
                "finished_on" : "19 May 2026"
            }
        )

        tool_call_one = ToolCall(
            tool_name = "fastqc",
            status = ToolStatus.COMPLETED,
            input = tool_input_one,
            output = tool_output_one
        )

        tool_call_two = ToolCall(
            tool_name = "samtools",
            status = ToolStatus.COMPLETED,
            input = tool_input_two,
            output = tool_output_two
        )

        response = AgentResponse(
            status = AgentStatus.COMPLETED,
            message = "Analysis finished",
            tool_calls = [tool_call_one, tool_call_two]
        )

        self.assertEqual(response.status, AgentStatus.COMPLETED)
        self.assertEqual(len(response.tool_calls), 2)
        self.assertEqual(response.tool_calls[0].tool_name, "fastqc")
        self.assertEqual(response.tool_calls[1].tool_name, "samtools")
        self.assertEqual(response.tool_calls[0].output.metrics["files_completed"], 12)
        self.assertEqual(response.tool_calls[1].output.metrics["files_completed"], 14)

    
    def test_agent_response_serialization(self):

        response = AgentResponse(
            status=AgentStatus.COMPLETED,
            message="Agent Response is completed"
        )

        valid_json = response.model_dump_json()

        self.assertIsInstance(valid_json, str)

        parsed_json = json.loads(valid_json)

        self.assertEqual(parsed_json["status"], "completed")
        self.assertEqual(parsed_json["message"], "Agent Response is completed")


    def test_agent_response_deserialization(self):

        json_string = {
            "status" : "completed",
            "message" : "Agent response completed",
            "tool_calls" : [] 
        }

        json_string = json.dumps(json_string)

        json_deserialize = AgentResponse.model_validate_json(json_string)

        self.assertEqual(json_deserialize.status, AgentStatus.COMPLETED)
        self.assertEqual(json_deserialize.message,  "Agent response completed")
        self.assertEqual(json_deserialize.tool_calls, [])


if __name__ == "__main__":
    unittest.main()
