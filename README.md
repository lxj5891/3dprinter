# 拓竹P2S打印机定时打印系统

这是一个用于连接和控制拓竹（Bambu Lab）P2S 3D打印机的Python应用程序，支持定时打印功能。

## 功能特性

- ✅ 连接拓竹P2S打印机（通过MQTT协议）
- ✅ 实时获取打印机状态
- ✅ 控制打印机灯光
- ✅ 启动、暂停、恢复、停止打印任务
- ✅ 定时打印功能（指定时间执行）
- ✅ 间隔打印功能（按固定间隔执行）
- ✅ 日志记录和任务管理

## 系统要求

- Python 3.10 或更高版本
- 拓竹P2S打印机
- 打印机和电脑在同一局域网内

## 安装步骤

### 1. 克隆或下载项目

```bash
cd d:\work\3dprinter
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

## 配置说明

### 获取打印机信息

在使用前，需要获取以下打印机信息：

#### 1. IP地址
- 在打印机上：设置 > WLAN > IP
- 例如：`192.168.1.200`

#### 2. 访问码（Access Code）
- 在打印机上：设置 > WLAN > Access Code
- 例如：`12347890`

#### 3. 序列号（Serial Number）
- 参考官方文档：https://wiki.bambulab.com/en/general/find-sn
- 例如：`AC12309BH109`

### 修改配置文件

编辑 `config.py` 文件，填入您的打印机信息：

```python
PRINTER_IP = '192.168.1.200'  # 您的打印机IP地址
PRINTER_SERIAL = 'YOUR_SERIAL_NUMBER'  # 您的打印机序列号
PRINTER_ACCESS_CODE = 'YOUR_ACCESS_CODE'  # 您的访问码

# 定时打印任务配置
PRINT_JOBS = [
    {
        'job_id': 'morning_print',
        'file_path': '/path/to/your/model1.3mf',  # 3MF文件路径
        'schedule_time': '08:00',  # 执行时间（24小时制）
        'description': '早晨定时打印'
    },
    {
        'job_id': 'evening_print',
        'file_path': '/path/to/your/model2.3mf',
        'schedule_time': '18:00',
        'description': '晚上定时打印'
    }
]

# 间隔打印任务配置（可选）
INTERVAL_JOBS = [
    {
        'job_id': 'interval_print',
        'file_path': '/path/to/your/model3.3mf',
        'interval_minutes': 120,  # 每120分钟执行一次
        'description': '每2小时打印一次'
    }
]
```

## 使用方法

### 方式1：运行主程序（推荐）

```bash
python main.py
```

这将启动定时打印服务，按照 `config.py` 中配置的任务自动执行。

### 方式2：直接测试打印机连接

```bash
python bambu_printer.py
```

这将测试打印机连接并执行基本操作（开关灯光）。

### 方式3：自定义定时任务

```bash
python scheduled_printer.py
```

或者在您的代码中使用：

```python
from scheduled_printer import ScheduledPrinter

# 创建调度器
scheduler = ScheduledPrinter('192.168.1.200', 'YOUR_ACCESS_CODE', 'YOUR_SERIAL')

# 添加定时任务（每天指定时间执行）
scheduler.add_job(
    job_id='morning_print',
    file_path='/path/to/model.3mf',
    schedule_time='08:00',
    description='早晨打印任务'
)

# 添加间隔任务（每隔N分钟执行）
scheduler.add_interval_job(
    job_id='hourly_print',
    file_path='/path/to/model.3mf',
    interval_minutes=60,
    description='每小时打印一次'
)

# 查看所有任务
scheduler.list_jobs()

# 启动服务
scheduler.start()
```

## 项目结构

```
3dprinter/
├── bambu_printer.py        # 打印机连接和控制类
├── scheduled_printer.py    # 定时打印调度器
├── config.py              # 配置文件
├── main.py                # 主程序入口
├── requirements.txt       # Python依赖
├── README.md             # 说明文档
└── printer_scheduler.log # 运行日志（自动生成）
```

## API说明

### BambuP2SPrinter 类

打印机控制类，提供基本的打印机操作功能。

#### 主要方法：

- `connect()` - 连接打印机
- `disconnect()` - 断开连接
- `get_status()` - 获取打印机状态
- `upload_file(local_file_path)` - 上传文件到打印机
- `start_print(file_path, plate_number=1, upload_if_local=True)` - 开始打印
  - 如果是本地文件路径，会自动上传到打印机后再打印
  - `plate_number`: 打印平台编号（默认1）
  - `upload_if_local`: 是否自动上传本地文件（默认True）
- `pause_print()` - 暂停打印
- `resume_print()` - 恢复打印
- `stop_print()` - 停止打印
- `turn_light_on()` - 打开灯光
- `turn_light_off()` - 关闭灯光

### ScheduledPrinter 类

定时打印调度器，支持定时和间隔打印任务。

#### 主要方法：

- `add_job(job_id, file_path, schedule_time, description)` - 添加定时任务
- `add_interval_job(job_id, file_path, interval_minutes, description)` - 添加间隔任务
- `remove_job(job_id)` - 移除任务
- `list_jobs()` - 列出所有任务
- `start()` - 启动调度服务
- `stop()` - 停止调度服务

## 日志

程序运行时会生成日志文件 `printer_scheduler.log`，记录所有操作和错误信息。

## 注意事项

1. **网络连接**：确保电脑和打印机在同一局域网内
2. **文件路径**：
   - 可以使用本地文件路径（如 `D:\test\test.3mf`），程序会自动上传到打印机
   - 上传后的文件会保存在打印机存储中，文件名为原文件名
3. **打印机状态**：定时任务执行前会检查打印机状态
4. **安全性**：不要将访问码提交到公共代码库
5. **停止服务**：按 `Ctrl+C` 可以安全停止定时服务
6. **SSL警告**：日志中的 `something bad happened` 是SSL握手警告，可以忽略，不影响功能

## 故障排除

### 连接失败
- 检查IP地址是否正确
- 检查访问码和序列号是否正确
- 确认打印机和电脑在同一网络

### 打印任务无法启动
- 检查文件路径是否正确
- 确认打印机当前没有正在执行的任务
- 查看日志文件了解详细错误信息

## 依赖库

- **bambulabs-api** (>=2.6.6) - 拓竹打印机API库
- **schedule** (>=1.2.0) - Python任务调度库

## 许可证

本项目仅供学习和个人使用。

## 免责声明

本项目是独立开发的工具，与拓竹实验室（Bambu Lab）无关。使用本软件造成的任何损失，开发者不承担责任。

## 参考资料

- [Bambu Lab 官方Wiki](https://wiki.bambulab.com/)
- [bambulabs-api 文档](https://bambutools.github.io/bambulabs_api/)
- [Python schedule 库文档](https://schedule.readthedocs.io/)
