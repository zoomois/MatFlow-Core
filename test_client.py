# test_client.py
import requests
import time

BASE_URL = "http://127.0.0.1:8000"

def demo():
    print("🚀 开始演示 MatFlow-Core 工作流...\n")
    
    # 1. 提交任务
    print("1. [客户端] 提交 LiCoO2 计算任务...")
    response = requests.post(f"{BASE_URL}/submit_job", json={"material_name": "LiCoO2"})
    data = response.json()
    task_id = data["task_id"]
    print(f"   ✅ 任务已提交，ID: {task_id}")
    print(f"   📝 服务端返回: {data['message']}\n")
    
    # 2. 轮询状态
    print("2. [客户端] 开始轮询任务状态...")
    while True:
        status_res = requests.get(f"{BASE_URL}/status/{task_id}")
        status_data = status_res.json()
        
        status = status_data['status']
        progress = status_data['progress']
        
        print(f"   ⏳ 当前状态: {status} | 进度: {progress}%")
        
        if status == "Success":
            print(f"\n🎉 任务完成！结果: {status_data['result']}")
            break
        elif status == "Failed":
            print("❌ 任务失败")
            break
            
        time.sleep(1)

if __name__ == "__main__":
    demo()