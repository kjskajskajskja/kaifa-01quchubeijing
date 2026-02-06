from PIL import Image
import os
import requests
import time




def keep_only_red(input_path, output_path, tolerance = 60):
    """
    将输入图片转换为PNG格式，并仅保留红色区域，其他区域（包括近似白色区域）设为透明

    参数:
        input_path: 输入图片路径
        output_path: 输出PNG图片路径
        tolerance: 颜色容差，数值越大，允许的"近似白色"范围越广（0 - 255）
    """
    if not 0 <= tolerance <= 255:
        raise ValueError("tolerance must be between 0 and 255")

    # 打开图片
    with Image.open(input_path) as img:
        # 转换为RGBA模式（支持透明通道）
        img = img.convert("RGBA")

        # 获取像素数据
        data = img.getdata()

        new_data = []
        # 白色的RGB值是(255, 255, 255)
        # 遍历每个像素，判断是否为近似白色或非红色区域
        for item in data:
            r, g, b, a = item
            # 判断是否在白色范围内（考虑容差）或绿色和蓝色分量占比较大（非红色区域）
            if (abs(r - 255) <= tolerance and
                    abs(g - 255) <= tolerance and
                    abs(b - 255) <= tolerance) or (g > r or b > r):
                # 设为透明（alpha值为0）
                new_data.append((255, 255, 255, 0))
            else:
                # 保留原像素
                new_data.append(item)

        # 更新图片数据
        img.putdata(new_data)

        # 保存为PNG格式
        img.save(output_path, "PNG")
        print(f"转换完成，已保存至: {output_path}")




if __name__ == "__main__":
    input_image = r"D:\pythonyongtu\1shuru\2323121.jpg"
    output_folder = r"D:\pythonyongtu\2shuchu"
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    output_image = os.path.join(output_folder, "output50.png")
    color_tolerance = 50
    keep_only_red(input_image,output_image,color_tolerance)



