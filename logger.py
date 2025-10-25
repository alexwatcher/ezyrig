import logging

logging.basicConfig(level=logging.DEBUG, format='[%(name)s] %(levelname)s: %(message)s')

_logger = logging.getLogger("EzyRig")

def debug(text):
    _logger.debug(text)

def info(text):
    _logger.info(text)
    
def warn(text):
    _logger.warn(text)

def error(text):
    _logger.error(text)
