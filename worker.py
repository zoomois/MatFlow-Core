# worker.py
import time
from task_manager import TaskManager

def run_pwmat_simulation(task_id):
    """
    模拟一个耗时的材料计算任务 (PWmat)
    真实场景中，这里会调用 HPC 集群接口或执行二进制文件
    """
    try:
        # 阶段 1: 初始化与环境检查
        TaskManager.update_status(task_id, "Running", 10)
        print(f"⏳ [{task_id}] 正在初始化计算环境...")
        time.sleep(2) 
        
        # 阶段 2: SCF 迭代 (核心计算，最耗时)
        TaskManager.update_status(task_id, "Running", 50)
        print(f"⚛️ [{task_id}] 正在进行电子步迭代 (SCF)...")
        time.sleep(3) 
        
        # 阶段 3: 结果后处理
        TaskManager.update_status(task_id, "Running", 90)
        print(f"📊 [{task_id}] 正在生成能带结构与态密度...")
        time.sleep(1) 
        
        # 完成
        result = {
            "total_energy": -1234.5678, 
            "force": 0.0012,
            "file_path": "/data/results/case_01.out"
        }
        TaskManager.update_status(task_id, "Success", 100, result)
        print(f"✅ [{task_id}] 计算完成！")
        
    except Exception as e:
        TaskManager.update_status(task_id, "Failed", 0, str(e))
        print(f"❌ [{task_id}] 计算出错: {e}")