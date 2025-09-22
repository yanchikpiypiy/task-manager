import enum


class WorkspaceRole(str, enum.Enum):
    OWNER = "OWNER"
    ADMIN = "ADMIN"
    MEMBER = "MEMBER"


class WorkspaceStatus(str, enum.Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    ARCHIVED = "ARCHIVED"


class ProjectStatus(str, enum.Enum):
    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"
    ARCHIVED = "ARCHIVED"


class TicketStatus(str, enum.Enum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    REVIEWED = "REVIEW"
    QA = "QA"
    DONE = "DONE"
    CLOSED = "CLOSED"


class TicketPriority(str, enum.Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class TicketType(str, enum.Enum):
    TASK = "TASK"
    BUG = "BUG"
    FEATURE = "FEATURE"
    REFACTOR = "REFACTOR"
    DOCS = "DOCS"
    TEST = "TEST"
    SECURITY = "SECURITY"
    DEPLOYMENT = "DEPLOYMENT"
