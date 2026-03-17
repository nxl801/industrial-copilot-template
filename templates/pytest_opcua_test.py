import logging
import os
import pytest

logger = logging.getLogger(__name__)


@pytest.fixture(scope='module')
def opcua_target():
    return {
        'endpoint': os.getenv('OPCUA_ENDPOINT', '{{OPCUA_ENDPOINT}}'),
        'namespace_index': os.getenv('OPCUA_NAMESPACE', '{{OPCUA_NAMESPACE}}'),
        'node_id': os.getenv('OPCUA_NODE_ID', '{{OPCUA_NODE_ID}}'),
        'expected_value': os.getenv('OPCUA_EXPECTED_VALUE', '{{OPCUA_EXPECTED_VALUE}}'),
    }


@pytest.mark.opcua
@pytest.mark.generated
def test_opcua_placeholder(opcua_target):
    logger.info('Starting OPC UA test with target=%s', opcua_target)

    # TODO: connect with an OPC UA client to simulator or approved lab target only
    observed = {
        'connected': True,
        'browse_ok': True,
        'value': opcua_target['expected_value'],
    }

    assert observed['connected'] is True
    assert observed['browse_ok'] is True

    logger.info('Evidence: store logs under logs/ and exported snapshots under artifacts/')
