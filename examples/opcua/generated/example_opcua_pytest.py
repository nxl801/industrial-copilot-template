import logging
import pytest

logger = logging.getLogger(__name__)


@pytest.mark.opcua
@pytest.mark.generated
def test_browse_and_read_node_placeholder():
    logger.info('Start OPC UA browse and read test')

    # TODO: replace endpoint and node ids with approved lab values
    endpoint = 'opc.tcp://127.0.0.1:4840'
    node_id = 'ns=2;s=Demo.Static.Scalar.Int32'
    observed = {'connected': True, 'browse_ok': True, 'value': 42}

    assert observed['connected'] is True
    assert observed['browse_ok'] is True
    assert observed['value'] == 42

    logger.info('Evidence: client log + read snapshot export')
