import os
import requests
from typing import Dict, Any, Optional

class VeoAPIClient:
    """VEO 3.1 API 客户端，用于视频生成"""
    
    BASE_URL = "https://api.veo.world/v3.1"
    
    def __init__(self, api_key: Optional[str] = None):
        """
        初始化 VEO API 客户端
        
        :param api_key: VEO API 密钥，默认从环境变量读取
        """
        self.api_key = api_key or os.getenv('VEO_API_KEY')
        if not self.api_key:
            raise ValueError("需要设置 VEO_API_KEY 环境变量")
    
    def generate_video(self, prompt: str, options: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        使用 VEO 3.1 API 生成视频
        
        :param prompt: 视频生成文本描述
        :param options: 可选的生成参数
        :return: API 响应结果
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "prompt": prompt,
            "model": "veo-1",
            "resolution": "1080p",
            "style": "cinematic"
        }
        
        # 如果有额外参数，更新 payload
        if options:
            payload.update(options)
        
        try:
            response = requests.post(
                f"{self.BASE_URL}/generations", 
                headers=headers, 
                json=payload
            )
            response.raise_for_status()
            return response.json()
        
        except requests.RequestException as e:
            print(f"API 调用错误: {e}")
            return {}
    
    def get_video_status(self, video_id: str) -> Dict[str, Any]:
        """
        获取视频生成状态
        
        :param video_id: 视频生成任务 ID
        :return: 视频状态信息
        """
        headers = {"Authorization": f"Bearer {self.api_key}"}
        
        try:
            response = requests.get(
                f"{self.BASE_URL}/generations/{video_id}", 
                headers=headers
            )
            response.raise_for_status()
            return response.json()
        
        except requests.RequestException as e:
            print(f"状态查询错误: {e}")
            return {}

def main():
    """演示 VEO API 使用示例"""
    try:
        client = VeoAPIClient()
        
        # 科技感的未来城市视频生成示例
        video_prompt = (
            "A sweeping aerial view of a futuristic metropolis at sunset, "
            "with flying autonomous vehicles, holographic billboards, "
            "and sleek architectural structures. Cinematic and high-tech atmosphere."
        )
        
        print("🚀 正在生成视频...")
        result = client.generate_video(video_prompt)
        
        if result:
            video_id = result.get('id')
            print(f"📹 视频生成任务 ID: {video_id}")
            
            # 查询视频状态
            status = client.get_video_status(video_id)
            print("📊 视频状态:", status)
        else:
            print("❌ 视频生成失败")
    
    except Exception as e:
        print(f"❌ 发生错误: {e}")

if __name__ == "__main__":
    main()