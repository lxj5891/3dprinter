import time
import logging
import os
from typing import Optional
import bambulabs_api as bl

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class BambuP2SPrinter:
    def __init__(self, ip: str, access_code: str, serial: str):
        self.ip = ip
        self.access_code = access_code
        self.serial = serial
        self.printer: Optional[bl.Printer] = None
        self.connected = False
    
    def connect(self) -> bool:
        try:
            logger.info(f'正在连接到拓竹P2S打印机')
            logger.info(f'IP: {self.ip}')
            logger.info(f'序列号: {self.serial}')
            
            self.printer = bl.Printer(self.ip, self.access_code, self.serial)
            self.printer.connect()
            
            logger.info('等待MQTT连接建立...')
            time.sleep(5)
            
            self.connected = True
            logger.info('成功连接到打印机')
            return True
            
        except Exception as e:
            logger.error(f'连接打印机失败: {str(e)}')
            self.connected = False
            return False
    
    def disconnect(self):
        if self.printer and self.connected:
            try:
                self.printer.disconnect()
                self.connected = False
                logger.info('已断开打印机连接')
            except Exception as e:
                logger.error(f'断开连接失败: {str(e)}')
    
    def get_status(self, retry_count: int = 3) -> dict:
        if not self.connected or not self.printer:
            logger.warning('打印机未连接')
            return {}
        
        for attempt in range(retry_count):
            try:
                status = self.printer.get_state()
                if status != 'UNKNOWN':
                    logger.info(f'打印机状态: {status}')
                    return status
                else:
                    if attempt < retry_count - 1:
                        logger.warning(f'打印机数据未就绪，重试 {attempt + 1}/{retry_count}...')
                        time.sleep(2)
                    else:
                        logger.warning('打印机状态: UNKNOWN (数据未同步)')
                        return {}
            except Exception as e:
                if attempt < retry_count - 1:
                    logger.warning(f'获取状态失败，重试 {attempt + 1}/{retry_count}: {str(e)}')
                    time.sleep(2)
                else:
                    logger.error(f'获取状态失败: {str(e)}')
                    return {}
        return {}
    
    def turn_light_on(self) -> bool:
        if not self.connected or not self.printer:
            logger.warning('打印机未连接')
            return False
        
        try:
            self.printer.turn_light_on()
            logger.info('已打开灯光')
            return True
        except Exception as e:
            logger.error(f'打开灯光失败: {str(e)}')
            return False
    
    def turn_light_off(self) -> bool:
        if not self.connected or not self.printer:
            logger.warning('打印机未连接')
            return False
        
        try:
            self.printer.turn_light_off()
            logger.info('已关闭灯光')
            return True
        except Exception as e:
            logger.error(f'关闭灯光失败: {str(e)}')
            return False
    
    def upload_file(self, local_file_path: str) -> bool:
        if not self.connected or not self.printer:
            logger.warning('打印机未连接')
            return False
        
        if not os.path.exists(local_file_path):
            logger.error(f'文件不存在: {local_file_path}')
            return False
        
        try:
            logger.info(f'正在上传文件: {local_file_path}')
            file_name = os.path.basename(local_file_path)
            
            with open(local_file_path, 'rb') as f:
                result = self.printer.upload_file(f, file_name)
            
            if result is False:
                logger.error(f'文件上传失败: FTP错误 (553 Could not create file)')
                logger.warning('可能原因: 1.打印机存储空间不足 2.文件名包含特殊字符 3.权限问题')
                logger.info('尝试直接使用打印机上已有的文件...')
                return False
            
            logger.info(f'文件上传成功: {file_name}')
            time.sleep(3)
            return True
        except Exception as e:
            logger.error(f'上传文件失败: {str(e)}')
            return False
    
    def start_print(self, file_path: str, plate_number: int = 1, upload_if_local: bool = True) -> bool:
        if not self.connected or not self.printer:
            logger.warning('打印机未连接')
            return False
        
        try:
            if os.path.isabs(file_path) and os.path.exists(file_path) and upload_if_local:
                logger.info(f'检测到本地文件，先上传到打印机')
                upload_success = self.upload_file(file_path)
                file_name = os.path.basename(file_path)
                
                if not upload_success:
                    logger.warning(f'上传失败，尝试使用打印机上已有的文件: {file_name}')
            else:
                file_name = file_path
            
            logger.info(f'开始打印文件: {file_name}')
            self.printer.start_print(file_name, plate_number=plate_number)
            logger.info('打印任务已启动')
            return True
        except Exception as e:
            logger.error(f'启动打印失败: {str(e)}')
            return False
    
    def pause_print(self) -> bool:
        if not self.connected or not self.printer:
            logger.warning('打印机未连接')
            return False
        
        try:
            self.printer.pause()
            logger.info('打印已暂停')
            return True
        except Exception as e:
            logger.error(f'暂停打印失败: {str(e)}')
            return False
    
    def resume_print(self) -> bool:
        if not self.connected or not self.printer:
            logger.warning('打印机未连接')
            return False
        
        try:
            self.printer.resume()
            logger.info('打印已恢复')
            return True
        except Exception as e:
            logger.error(f'恢复打印失败: {str(e)}')
            return False
    
    def stop_print(self) -> bool:
        if not self.connected or not self.printer:
            logger.warning('打印机未连接')
            return False
        
        try:
            self.printer.stop()
            logger.info('打印已停止')
            return True
        except Exception as e:
            logger.error(f'停止打印失败: {str(e)}')
            return False


if __name__ == '__main__':

    IP = '192.168.3.138'
    SERIAL = '22E8BJ5B1104432'
    ACCESS_CODE = '34481b90'
    printer = BambuP2SPrinter(IP, ACCESS_CODE, SERIAL)
    
    if printer.connect():
        logger.info('\n获取打印机状态...')
        status = printer.get_status()
        
        if status:
            logger.info('\n开始灯光测试（循环10次）...')
            for i in range(10):
                logger.info(f'第 {i+1} 次循环')
                printer.turn_light_on()
                time.sleep(2)
                printer.turn_light_off()
                time.sleep(2)
        else:
            logger.warning('\n无法获取打印机状态，但仍尝试控制灯光...')
            printer.turn_light_on()
            time.sleep(3)
            printer.turn_light_off()
        
        printer.disconnect()
