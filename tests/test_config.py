from accounting_agent import config


def test_config_loads():
    assert hasattr(config, "LLM_API_KEY")
    assert hasattr(config, "LLM_MODEL")
