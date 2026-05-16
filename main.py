import requests
import base64
import os

# -------------------------- 你的百度AI密钥 --------------------------
API_KEY = "NsHeN1tKpszepiFrvATTKe1d"
SECRET_KEY = "2kGOrw181Zo96sJ9A0siQt8XKInyHHuF"
# -------------------------------------------------------------------

def get_access_token():
    """获取百度AI的access_token"""
    url = "https://aip.baidubce.com/oauth/2.0/token"
    params = {
        "grant_type": "client_credentials",
        "client_id": API_KEY,
        "client_secret": SECRET_KEY
    }
    response = requests.post(url, params=params)
    if response.status_code == 200:
        return response.json()["access_token"]
    else:
        print("❌ 获取token失败，请检查API_KEY和SECRET_KEY")
        return None

def image_to_base64(image_path):
    """将本地图片转为base64编码"""
    if not os.path.exists(image_path):
        print(f"❌ 文件不存在：{image_path}")
        return None
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def identify_objects(image_base64, access_token):
    """调用百度AI看图识物接口"""
    url = "https://aip.baidubce.com/rest/2.0/image-classify/v2/advanced_general"
    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    data = {
        "image": image_base64,
        "top_num": 5  # 返回前5个识别结果
    }
    params = {"access_token": access_token}

    response = requests.post(url, headers=headers, params=params, data=data)
    if response.status_code == 200:
        return response.json()
    else:
        print("❌ 识别请求失败")
        return None

def print_result(result):
    """格式化打印识别结果"""
    if not result or "result" not in result:
        print("未识别到有效内容")
        return

    print("\n" + "="*40)
    print("📸 看图识物结果")
    print("="*40)
    for idx, item in enumerate(result["result"], 1):
        keyword = item["keyword"]
        score = round(item["score"] * 100, 2)  # 置信度转百分比
        root = item.get("root", "无")
        print(f"{idx}. 识别物体：{keyword}")
        print(f"   置信度：{score}%")
        print(f"   所属类别：{root}\n")

def main():
    print("🔍 欢迎使用看图识物小程序（输入exit退出）")
    access_token = get_access_token()
    if not access_token:
        return

    while True:
        image_path = input("请输入图片路径（如：test.jpg）：").strip()
        if image_path.lower() == "exit":
            print("👋 退出程序")
            break

        image_base64 = image_to_base64(image_path)
        if not image_base64:
            continue

        print("正在识别中...")
        result = identify_objects(image_base64, access_token)
        print_result(result)

if __name__ == "__main__":
    main()