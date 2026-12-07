from enum import Enum

class AgentStatus(str, Enum):
    RECIEVED = "received"
    VALIDATING = "validating"
    PLANNING = "planning"
    AWAITING_APPROVAL = "awaiting_approval"
    WAITING_FOR_INPUT = "waiting_for_input"
    SUBMITTED = "submitted"
    QUEUED = "queued"
    RUNNING	= "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class ToolStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    SKIPPED = "skipped"
    CANCELLED = "cancelled"