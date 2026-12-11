import pytest
from hospital import Hospital

@pytest.fixture
def hospital() -> Hospital:
    return Hospital()