import os
import requests
from typing import Dict, Optional

class VeoAPIClient:
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('VEO_API_KEY')
        if not self.api_key:
            raise ValueError("需要设置 VEO_API_KEY")
        
        self.base_url = "https://api.veo.world/v3.1"
    
    def generate_video(self, prompt: str, options: Optional[Dict] = None) -> Dict:
        """
        使用 VEO 3.1 API 生成视频
        
        :param prompt: 视频生成文本描述
        :param options: 可选的生成参数
        :return: API 响应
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
        
        if options:
            payload.update(options)
        
        try:
            response = requests.post(
                f"{self.base_url}/generations", 
                headers=headers, 
                json=payload
            )
            response.raise_for_status()
            return response.json()
        
        except requests.RequestException as e:
            print(f"API 调用错误: {e}")
            return {}

def main():
    # 演示 API 调用
    client = VeoAPIClient()
    
    # 生成科技感的未来城市视频
    prompt = "A futuristic cityscape with flying cars and holographic billboards"
    
    result = client.generate_video(prompt)
    print("视频生成结果:", result)

if __name__ == "__main__":
    main()
