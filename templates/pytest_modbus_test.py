import logging
import os
import pytest

logger = logging.getLogger(__name__)


@pytest.fixture(scope='module')
def modbus_target():
    return {
        'mode': os.getenv('MODBUS_MODE', 'tcp'),
        'host': os.getenv('MODBUS_HOST', '{{MODBUS_HOST}}'),
        'port': int(os.getenv('MODBUS_PORT', '{{MODBUS_PORT}}')),
        'unit_id': int(os.getenv('MODBUS_UNIT_ID', '{{MODBUS_UNIT_ID}}')),
        'register': int(os.getenv('MODBUS_REGISTER', '{{MODBUS_REGISTER}}')),
    }


@pytest.mark.modbus
@pytest.mark.generated
def test_modbus_placeholder(modbus_target):
    logger.info('Starting Modbus test with target=%s', modbus_target)

    # TODO: use pymodbus client for TCP or RTU as appropriate
    # TODO: connect only to simulator or approved lab target

    request = {
        'function_code': '{{FUNCTION_CODE}}',
        'register': modbus_target['register'],
    }
    response = {
        'is_error': False,
        'value': 123,
        'exception_code': None,
    }

    logger.info('Request=%s Response=%s', request, response)

    # TODO: replace with real assertions from testcase
    assert response['is_error'] is False

    logger.info('Evidence: store logs under logs/ and packet captures under artifacts/')
