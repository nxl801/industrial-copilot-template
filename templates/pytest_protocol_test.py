import logging
import os
import pytest

logger = logging.getLogger(__name__)


@pytest.fixture(scope='module')
def target_config():
    return {
        'host': os.getenv('TARGET_HOST', '{{TARGET_HOST}}'),
        'port': int(os.getenv('TARGET_PORT', '{{TARGET_PORT}}')),
        'protocol': os.getenv('TARGET_PROTOCOL', '{{PROTOCOL}}'),
    }


@pytest.mark.protocol
@pytest.mark.generated
def test_protocol_placeholder(target_config):
    logger.info('Starting generated industrial protocol test: %s', target_config)

    # TODO: connect to simulator or approved lab target only
    # TODO: implement safe request / response flow for the chosen protocol

    observed = {
        'connected': True,
        'error': False,
        'details': 'placeholder',
    }

    assert observed['connected'] is True
    assert observed['error'] is False

    logger.info('Store logs under logs/ and packet captures under artifacts/')
