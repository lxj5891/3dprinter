from bambu_printer import BambuP2SPrinter
from scheduled_printer import ScheduledPrinter
import time


def example_basic_connection():
    print("=" * 60)
    print("示例1: 基本连接和控制")
    print("=" * 60)
    
    IP = '192.168.1.200'
    SERIAL = 'YOUR_SERIAL_NUMBER'
    ACCESS_CODE = 'YOUR_ACCESS_CODE'
    
    printer = BambuP2SPrinter(IP, ACCESS_CODE, SERIAL)
    
    if printer.connect():
        print("\n✓ 成功连接到打印机")
        
        status = printer.get_status()
        print(f"\n打印机状态: {status}")
        
        print("\n测试灯光控制...")
        printer.turn_light_on()
        time.sleep(2)
        printer.turn_light_off()
        
        printer.disconnect()
        print("\n✓ 已断开连接")
    else:
        print("\n✗ 连接失败")


def example_scheduled_print():
    print("\n" + "=" * 60)
    print("示例2: 定时打印")
    print("=" * 60)
    
    IP = '192.168.1.200'
    SERIAL = 'YOUR_SERIAL_NUMBER'
    ACCESS_CODE = 'YOUR_ACCESS_CODE'
    
    scheduler = ScheduledPrinter(IP, ACCESS_CODE, SERIAL)
    
    scheduler.add_job(
        job_id='test_print_1',
        file_path='/path/to/model1.3mf',
        schedule_time='09:00',
        description='上午9点打印任务'
    )
    
    scheduler.add_job(
        job_id='test_print_2',
        file_path='/path/to/model2.3mf',
        schedule_time='15:00',
        description='下午3点打印任务'
    )
    
    print("\n已添加的任务:")
    scheduler.list_jobs()
    
    print("\n提示: 调用 scheduler.start() 启动定时服务")


def example_interval_print():
    print("\n" + "=" * 60)
    print("示例3: 间隔打印")
    print("=" * 60)
    
    IP = '192.168.1.200'
    SERIAL = 'YOUR_SERIAL_NUMBER'
    ACCESS_CODE = 'YOUR_ACCESS_CODE'
    
    scheduler = ScheduledPrinter(IP, ACCESS_CODE, SERIAL)
    
    scheduler.add_interval_job(
        job_id='interval_test',
        file_path='/path/to/model.3mf',
        interval_minutes=30,
        description='每30分钟打印一次'
    )
    
    print("\n已添加的间隔任务:")
    scheduler.list_jobs()
    
    print("\n提示: 调用 scheduler.start() 启动定时服务")


def example_mixed_jobs():
    print("\n" + "=" * 60)
    print("示例4: 混合定时和间隔任务")
    print("=" * 60)
    
    IP = '192.168.1.200'
    SERIAL = 'YOUR_SERIAL_NUMBER'
    ACCESS_CODE = 'YOUR_ACCESS_CODE'
    
    scheduler = ScheduledPrinter(IP, ACCESS_CODE, SERIAL)
    
    scheduler.add_job(
        job_id='morning_print',
        file_path='/path/to/morning_model.3mf',
        schedule_time='08:00',
        description='早晨定时打印'
    )
    
    scheduler.add_job(
        job_id='evening_print',
        file_path='/path/to/evening_model.3mf',
        schedule_time='20:00',
        description='晚上定时打印'
    )
    
    scheduler.add_interval_job(
        job_id='hourly_check',
        file_path='/path/to/test_model.3mf',
        interval_minutes=60,
        description='每小时测试打印'
    )
    
    print("\n所有任务:")
    scheduler.list_jobs()
    
    print("\n提示: 调用 scheduler.start() 启动定时服务")
    print("提示: 按 Ctrl+C 停止服务")


if __name__ == '__main__':
    print("拓竹P2S打印机 - 使用示例")
    print("\n请根据需要取消注释相应的示例函数\n")
    
    example_basic_connection()
    
    example_scheduled_print()
    
    example_interval_print()
    
    example_mixed_jobs()
    
    print("\n" + "=" * 60)
    print("示例演示完成")
    print("=" * 60)
    print("\n修改 config.py 配置文件后，运行 main.py 启动定时服务")
