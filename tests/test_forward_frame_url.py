from types import SimpleNamespace
from typing import cast
from urllib.parse import parse_qs, urlparse

from bs4 import BeautifulSoup

from sei_cli.client import SEIClient


def test_open_process_page_preserves_native_frame_query():
    outer = BeautifulSoup(
        '<iframe id="ifrArvore" src="controlador.php?acao=procedimento_visualizar'
        '&amp;id_procedimento=123&amp;infra_unidade_atual=456&amp;infra_hash=test"></iframe>',
        'lxml',
    )
    def get(url):
        assert parse_qs(urlparse(url).query) == {
            'acao': ['procedimento_visualizar'], 'id_procedimento': ['123'],
            'infra_unidade_atual': ['456'], 'infra_hash': ['test'],
        }
        return SimpleNamespace(text='inner page')

    client = SimpleNamespace(
        _navigate_to_process_page=lambda _: outer,
        _sei_url=lambda _: 'https://sei.invalid/sei/',
        _get=get,
    )
    assert SEIClient._open_process_page(cast(SEIClient, client), '123') == 'inner page'
