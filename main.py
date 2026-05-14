import logging
from scheduled_printer import ScheduledPrinter
from config import PRINTER_IP, PRINTER_SERIAL, PRINTER_ACCESS_CODE, PRINT_JOBS, INTERVAL_JOBS

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('printer_scheduler.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def main():
    logger.info('=' * 60)
    logger.info('拓竹P2S打印机定时打印系统')
    logger.info('=' * 60)
    
    scheduler = ScheduledPrinter(PRINTER_IP, PRINTER_ACCESS_CODE, PRINTER_SERIAL)
    
    logger.info('正在加载定时任务...')
    
    for job in PRINT_JOBS:
        scheduler.add_job(
            job_id=job['job_id'],
            file_path=job['file_path'],
            schedule_time=job['schedule_time'],
            description=job.get('description', '')
        )
    
    for job in INTERVAL_JOBS:
        scheduler.add_interval_job(
            job_id=job['job_id'],
            file_path=job['file_path'],
            interval_minutes=job['interval_minutes'],
            description=job.get('description', '')
        )
    
    logger.info('任务加载完成')
    scheduler.list_jobs()
    
    logger.info('启动定时服务...')
    scheduler.start()


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        logger.error(f'程序异常退出: {str(e)}', exc_info=True)
