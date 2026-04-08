from aip import AipImageClassify
from PIL import Image
import os

# -------------------------- 替换成你自己的百度AI信息 --------------------------
APP_ID = '7589923'
API_KEY = '1e1AZefcB79ZHvmTNoVMFLnK'
SECRET_KEY = '2AuV7PgAymCI10kNCPwEf61TQ5GZlGIc'
# ---------------------------------------------------------------------------

# 初始化百度AI图像识别客户端
client = AipImageClassify(APP_ID, API_KEY, SECRET_KEY)


# 读取图片文件的函数
def get_file_content(file_path):
    with open(file_path, 'rb') as fp:
        return fp.read()


# 主函数：图片识别
def recognize_image(image_path):
    # 检查图片是否存在
    if not os.path.exists(image_path):
        print(f"错误：图片文件 {image_path} 不存在！")
        return

    # 检查图片格式（支持jpg/png等常见格式）
    try:
        img = Image.open(image_path)
        print(f"图片信息：{img.format} {img.size}")
    except Exception as e:
        print(f"错误：不是有效的图片文件！{e}")
        return

    # 读取图片二进制数据
    image = get_file_content(image_path)

    # 调用百度AI通用物体识别接口
    print("正在调用AI识别图片...")
    result = client.advancedGeneral(image)

    # 处理返回结果
    if 'result' in result and len(result['result']) > 0:
        print("\n✅ 图片识别结果（置信度从高到低）：")
        for i, item in enumerate(result['result'][:5], 1):  # 只展示前5个最可能的结果
            name = item['keyword']
            score = round(item['score'] * 100, 2)  # 置信度转成百分比
            root = item['root']
            print(f"{i}. 物体/场景：{name} | 置信度：{score}% | 分类：{root}")
    else:
        print("\n❌ 识别失败，返回结果：", result)


# 程序入口
if __name__ == '__main__':
    print("=== 百度AI图片识别小工具 ===")
    # 让用户输入图片路径（也可以直接写死路径，比如 'test.jpg'）
    image_path = input("请输入要识别的图片路径（比如：test.jpg）：")
    recognize_image(image_path)