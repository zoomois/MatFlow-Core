# task_manager.py
import uuid
import threading
from datetime import datetime

# 模拟数据库，线程安全锁
TASK_DB = {}
db_lock = threading.Lock()

class TaskManager:
    @staticmethod
    def create_task(task_type, params):
        """创建新任务，生成唯一 ID"""
        task_id = str(uuid.uuid4())
        with db_lock:
            TASK_DB[task_id] = {
                "id": task_id,
                "type": task_type,
                "status": "Pending",  # 状态流转: Pending -> Running -> Success/Failed
                "progress": 0,        # 进度 0-100
                "params": params,
                "result": None,
                "created_at": datetime.now().isoformat()
            }
        return task_id

    @staticmethod
    def update_status(task_id, status, progress, result=None):
        """更新任务状态（供后台线程调用）"""
        with db_lock:
            if task_id in TASK_DB:
                TASK_DB[task_id]["status"] = status
                TASK_DB[task_id]["progress"] = progress
                if result:
                    TASK_DB[task_id]["result"] = result

    @staticmethod
    def get_task(task_id):
        """查询任务详情"""
        with db_lock:
            return TASK_DB.get(task_id)