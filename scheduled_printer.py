import time
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import schedule
from bambu_printer import BambuP2SPrinter

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ScheduledPrintJob:
    def __init__(self, job_id: str, file_path: str, schedule_time: str, description: str = ""):
        self.job_id = job_id
        self.file_path = file_path
        self.schedule_time = schedule_time
        self.description = description
        self.executed = False
        self.execution_time: Optional[datetime] = None
    
    def __repr__(self):
        return f"PrintJob(id={self.job_id}, file={self.file_path}, time={self.schedule_time}, executed={self.executed})"


class ScheduledPrinter:
    def __init__(self, ip: str, access_code: str, serial: str):
        self.printer = BambuP2SPrinter(ip, access_code, serial)
        self.jobs: List[ScheduledPrintJob] = []
        self.running = False
    
    def add_job(self, job_id: str, file_path: str, schedule_time: str, description: str = "") -> bool:
        try:
            job = ScheduledPrintJob(job_id, file_path, schedule_time, description)
            self.jobs.append(job)
            
            schedule.every().day.at(schedule_time).do(
                self._execute_job, job
            ).tag(job_id)
            
            logger.info(f'已添加定时打印任务: {job}')
            return True
        except Exception as e:
            logger.error(f'添加任务失败: {str(e)}')
            return False
    
    def add_interval_job(self, job_id: str, file_path: str, interval_minutes: int, description: str = "") -> bool:
        try:
            job = ScheduledPrintJob(job_id, file_path, f"每{interval_minutes}分钟", description)
            self.jobs.append(job)
            
            schedule.every(interval_minutes).minutes.do(
                self._execute_job, job
            ).tag(job_id)
            
            logger.info(f'已添加间隔打印任务: {job}')
            return True
        except Exception as e:
            logger.error(f'添加间隔任务失败: {str(e)}')
            return False
    
    def remove_job(self, job_id: str) -> bool:
        try:
            schedule.clear(job_id)
            
            self.jobs = [job for job in self.jobs if job.job_id != job_id]
            
            logger.info(f'已移除任务: {job_id}')
            return True
        except Exception as e:
            logger.error(f'移除任务失败: {str(e)}')
            return False
    
    def list_jobs(self) -> List[ScheduledPrintJob]:
        logger.info(f'当前共有 {len(self.jobs)} 个定时任务:')
        for job in self.jobs:
            status = "已执行" if job.executed else "待执行"
            logger.info(f'  - [{status}] {job}')
        return self.jobs
    
    def _execute_job(self, job: ScheduledPrintJob):
        logger.info(f'开始执行定时任务: {job.job_id}')
        logger.info(f'文件路径: {job.file_path}')
        logger.info(f'描述: {job.description}')
        
        if not self.printer.connected:
            logger.info('正在连接打印机...')
            if not self.printer.connect():
                logger.error('连接打印机失败，任务执行中止')
                return
        
        status = self.printer.get_status()
        logger.info(f'打印机当前状态: {status}')
        
        if self.printer.start_print(job.file_path):
            job.executed = True
            job.execution_time = datetime.now()
            logger.info(f'任务 {job.job_id} 执行成功，时间: {job.execution_time}')
        else:
            logger.error(f'任务 {job.job_id} 执行失败')
    
    def start(self):
        logger.info('启动定时打印服务...')
        
        if self.printer.connect():
            self.running = True
            logger.info('定时打印服务已启动，等待任务执行...')
            logger.info('按 Ctrl+C 停止服务')
            
            try:
                while self.running:
                    schedule.run_pending()
                    time.sleep(1)
            except KeyboardInterrupt:
                logger.info('收到停止信号')
                self.stop()
        else:
            logger.error('无法连接到打印机，服务启动失败')
    
    def stop(self):
        logger.info('正在停止定时打印服务...')
        self.running = False
        
        schedule.clear()
        
        if self.printer.connected:
            self.printer.disconnect()
        
        logger.info('定时打印服务已停止')


def main():
    
    IP = '192.168.3.138'
    SERIAL = '22E8BJ5B1104432'
    ACCESS_CODE = '34481b90'

    scheduler = ScheduledPrinter(IP, ACCESS_CODE, SERIAL)
    
    scheduler.add_job(
        job_id='morning_print',
        file_path='/path/to/model1.3mf',
        schedule_time='08:00',
        description='早晨定时打印任务'
    )
    
    scheduler.list_jobs()
    
    scheduler.start()


if __name__ == '__main__':
    main()
