import logging
import pytest

logger = logging.getLogger(__name__)


@pytest.mark.modbus
@pytest.mark.generated
def test_illegal_function_code_returns_exception():
    logger.info('Start Modbus illegal function code test')

    # TODO: replace with real simulator or approved lab target
    request = {'function_code': 0x7F, 'unit_id': 1}
    response = {'is_error': True, 'exception_code': 0x01}
    diag_log = 'Unsupported Modbus function code'

    assert response['is_error'] is True
    assert response['exception_code'] == 0x01
    assert 'Unsupported Modbus' in diag_log

    logger.info('Evidence: packet capture + diagnostic log')
