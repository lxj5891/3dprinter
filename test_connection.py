import time
import logging
import socket
import bambulabs_api as bl

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def test_network_connectivity(ip: str, port: int = 8883) -> bool:
    logger.info(f'测试网络连接: {ip}:{port}')
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        result = sock.connect_ex((ip, port))
        sock.close()
        
        if result == 0:
            logger.info(f'✓ 端口 {port} 可访问')
            return True
        else:
            logger.error(f'✗ 端口 {port} 无法访问 (错误代码: {result})')
            return False
    except Exception as e:
        logger.error(f'✗ 网络测试失败: {str(e)}')
        return False


def test_printer_connection(ip: str, access_code: str, serial: str):
    logger.info('=' * 60)
    logger.info('拓竹P2S打印机连接诊断')
    logger.info('=' * 60)
    
    logger.info(f'打印机IP: {ip}')
    logger.info(f'序列号: {serial}')
    logger.info(f'访问码长度: {len(access_code)} 字符')
    
    logger.info('\n步骤1: 测试网络连接...')
    if not test_network_connectivity(ip, 8883):
        logger.error('网络连接失败！请检查：')
        logger.error('  1. 打印机是否开机')
        logger.error('  2. IP地址是否正确')
        logger.error('  3. 电脑和打印机是否在同一网络')
        logger.error('  4. 防火墙是否阻止了端口8883')
        return
    
    logger.info('\n步骤2: 尝试连接打印机...')
    try:
        printer = bl.Printer(ip, access_code, serial)
        printer.connect()
        
        logger.info('等待连接建立...')
        time.sleep(5)
        
        logger.info('\n步骤3: 获取打印机状态...')
        status = printer.get_state()
        logger.info(f'打印机状态: {status}')
        
        if status != 'UNKNOWN':
            logger.info('\n✓✓✓ 连接成功！✓✓✓')
            logger.info('打印机已正确连接，可以正常使用')
        else:
            logger.warning('\n⚠ 连接部分成功，但无法获取状态')
            logger.warning('可能的原因：')
            logger.warning('  1. 访问码不正确')
            logger.warning('  2. 打印机未启用LAN模式')
            logger.warning('  3. 序列号不匹配')
        
        logger.info('\n步骤4: 测试灯光控制...')
        printer.turn_light_on()
        logger.info('已发送开灯命令，请观察打印机灯光是否亮起')
        time.sleep(3)
        
        printer.turn_light_off()
        logger.info('已发送关灯命令，请观察打印机灯光是否熄灭')
        time.sleep(2)
        
        printer.disconnect()
        logger.info('\n测试完成')
        
    except Exception as e:
        logger.error(f'\n✗✗✗ 连接失败！✗✗✗')
        logger.error(f'错误信息: {str(e)}')
        logger.error('\n请检查：')
        logger.error('  1. 访问码是否正确（区分大小写）')
        logger.error('  2. 序列号是否正确')
        logger.error('  3. 打印机设置 > WLAN > LAN Only Mode 是否已启用')


if __name__ == '__main__':
    PRINTER_IP = '192.168.3.138'
    PRINTER_SERIAL = '22E8BJ5B1104432'
    PRINTER_ACCESS_CODE = '34481b90'
    
    logger.info('请确认以下信息：')
    logger.info(f'1. 打印机IP地址: {PRINTER_IP}')
    logger.info(f'2. 打印机序列号: {PRINTER_SERIAL}')
    logger.info(f'3. 访问码: {PRINTER_ACCESS_CODE}')
    logger.info('\n如果信息不正确，请修改本文件中的配置')
    input('\n按回车键开始测试...')
    
    test_printer_connection(PRINTER_IP, PRINTER_ACCESS_CODE, PRINTER_SERIAL)
