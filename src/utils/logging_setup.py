from loguru import logger
def get_logger(path):
    logger.add(str(path), rotation='2 MB', retention='10 files')
    return logger
