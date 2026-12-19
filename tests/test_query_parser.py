import pytest
from fastapi import HTTPException

from backend.app.algorithms.lexicon import translate


def test_query_merges_duplicates():
    assert translate("黄色行李箱黄色行李箱") == translate("黄色行李箱")


@pytest.mark.parametrize(
    "query", ["不要黄色行李箱", "没有白色面具", "排除红外套", "123"]
)
def test_unsupported_query_is_explicit(query):
    with pytest.raises(HTTPException) as error:
        translate(query)
    assert error.value.status_code == 422
