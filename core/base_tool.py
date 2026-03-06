from abc import ABC, abstractmethod
from core.logger import get_logger


class BaseTool(ABC):
    """
    Abstract base class for all tools.
    Every tool inherits: logger, config, and run() interface.
    """

    def __init__(self, config: dict):
        self.config = config
        self.logger = get_logger(self.__class__.__name__)

    @abstractmethod
    def run(self):
        """Every tool MUST implement this method."""
        pass

    def log_info(self, msg: str):
        self.logger.info(msg)

    def log_warning(self, msg: str):
        self.logger.warning(msg)

    def log_error(self, msg: str):
        self.logger.error(msg)


# ── Test it ───────────────────────────────────────────
if __name__ == "__main__":
    from core.logger import get_logger

    # Try creating BaseTool directly — should FAIL (it's abstract)
    try:
        t = BaseTool({})
    except TypeError as e:
        print(f"Correct - cannot create BaseTool directly: {e}")

    # Create a real subclass — should WORK
    class TestTool(BaseTool):
        def run(self):
            self.log_info("TestTool is running - OK")
            self.log_warning("TestTool warning - OK")

    tool = TestTool(config={"path": "~/Downloads"})
    tool.run()
    print("base_tool.py is working correctly")