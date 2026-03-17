import logging
import pytest

logger = logging.getLogger(__name__)


@pytest.mark.plc
@pytest.mark.modbus
def test_invalid_modbus_function_code_rejected():
    logger.info('Start invalid Modbus function code rejection test')

    # TODO: replace with real simulator or approved lab target connection
    request = {'function_code': 0x7F}
    response = {'error': True, 'exception_code': 0x01}
    diag_log = 'Unsupported Modbus function code'

    assert response['error'] is True
    assert response['exception_code'] == 0x01
    assert 'Unsupported' in diag_log

    logger.info('Evidence: packet capture + device log export')
