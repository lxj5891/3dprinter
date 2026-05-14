import logging
from bambu_printer import BambuP2SPrinter
from config import PRINTER_IP, PRINTER_SERIAL, PRINTER_ACCESS_CODE

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def print_now(file_path: str, description: str = ""):
    logger.info('=' * 60)
    logger.info('立即打印任务')
    logger.info('=' * 60)
    logger.info(f'文件: {file_path}')
    logger.info(f'描述: {description}')
    
    printer = BambuP2SPrinter(PRINTER_IP, PRINTER_ACCESS_CODE, PRINTER_SERIAL)
    
    if printer.connect():
        status = printer.get_status()
        logger.info(f'打印机状态: {status}')
        
        if printer.start_print(file_path):
            logger.info('✓ 打印任务已成功启动')
        else:
            logger.error('✗ 打印任务启动失败')
        
        printer.disconnect()
    else:
        logger.error('✗ 无法连接到打印机')


if __name__ == '__main__':
    FILE_PATH = 'D:\\test\\test.3mf'
    DESCRIPTION = '立即打印测试'
    
    print_now(FILE_PATH, DESCRIPTION)
