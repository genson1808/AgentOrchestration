import pytest

from src.agent.executor import AgentExecutor


class TestAgentExecutor:
    def test_accepts_positive_max_concurrent(self):
        executor = AgentExecutor(max_concurrent=1)

        assert executor.max_concurrent == 1

    @pytest.mark.parametrize("max_concurrent", [0, -1])
    def test_rejects_non_positive_max_concurrent(self, max_concurrent):
        with pytest.raises(ValueError, match="positive integer"):
            AgentExecutor(max_concurrent=max_concurrent)

    @pytest.mark.parametrize("max_concurrent", [True, 1.5, "2", None])
    def test_rejects_non_integer_max_concurrent(self, max_concurrent):
        with pytest.raises(ValueError, match="positive integer"):
            AgentExecutor(max_concurrent=max_concurrent)
