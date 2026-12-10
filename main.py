# main.py
from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel
from task_manager import TaskManager
from worker import run_pwmat_simulation

app = FastAPI(
    title="MatFlow-Core API",
    description="面向 AI4S 场景的异步任务编排引擎 (Demo for 龙讯旷腾)",
    version="1.0.0"
)

# 定义请求体模型
class JobRequest(BaseModel):
    material_name: str
    calc_type: str = "static" # 默认静态计算

@app.post("/submit_job")
def submit_job(request: JobRequest, background_tasks: BackgroundTasks):
    """
    提交计算任务
    核心亮点：立即返回 ID，不阻塞主线程，支持长耗时任务
    """
    # 1. 创建任务记录
    task_id = TaskManager.create_task(request.calc_type, request.dict())
    
    # 2. 放入后台执行 (关键！)
    # 真实场景中，这里可能是推送到 Redis 队列，由 Celery/RQ 消费
    background_tasks.add_task(run_pwmat_simulation, task_id)
    
    # 3. 立即返回
    return {
        "task_id": task_id, 
        "message": f"任务 {task_id} 已提交至队列，请轮询 /status/{task_id} 查看进度"
    }

@app.get("/status/{task_id}")
def get_status(task_id: str):
    """
    查询任务实时状态
    """
    task = TaskManager.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")
    return task

@app.get("/")
def root():
    return {"msg": "MatFlow-Core 服务运行中", "docs": "/docs"}