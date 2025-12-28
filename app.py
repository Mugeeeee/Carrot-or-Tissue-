import streamlit as st
import random
from PIL import Image
import os

# ===================== 配置项 =====================
# 图片路径（部署时需确保图片和app.py同目录）
IMAGE_PATHS = {
    "萝卜": "萝卜.png",
    "纸巾": "纸巾.png"
}
# 权重配置
WEIGHTS = {
    "萝卜": [0.7, 0.3],
    "纸巾": [0.3, 0.7]
}

# ===================== 页面美化 =====================
st.set_page_config(
    page_title="萝卜/纸巾随机选择器",
    page_icon="🎲",
    layout="centered"  # 居中布局（适配手机）
)
st.title("🎲 萝卜/纸巾随机选择器")

# ===================== 核心逻辑 =====================
# 1. 检查图片是否存在
def check_images():
    for name, path in IMAGE_PATHS.items():
        if not os.path.exists(path):
            st.error(f"未找到「{name}」图片，请上传 {path} 到程序目录！")
            return False
    return True

# 2. 加载并显示图片
def show_image(image_name):
    try:
        img = Image.open(IMAGE_PATHS[image_name])
        img.thumbnail((400, 400))  # 适配手机屏幕
        st.image(img, caption=image_name, use_column_width=True)
    except Exception as e:
        st.error(f"图片加载失败：{e}")

# 3. 主交互逻辑
if check_images():
    # 输入框（下拉选择，避免手动输入错误）
    user_choice = st.selectbox(
        "请选择你的选项",
        options=["萝卜", "纸巾"],
        index=None,
        placeholder="点击选择..."
    )
    
    # 提交按钮
    if st.button("提交", type="primary"):
        if not user_choice:
            st.warning("请先选择「萝卜」或「纸巾」！")
        else:
            # 随机选择
            weights = WEIGHTS[user_choice]
            random_result = random.choices(["萝卜", "纸巾"], weights=weights, k=1)[0]
            
            # 显示结果
            st.subheader("随机结果：")
            show_image(random_result)
            
            # 匹配判断
            if random_result == user_choice:
                st.success(f"🎉 蒸蚌！！")
            else:
                st.error(f"❌ ")

# 底部说明（可选）
#st.caption("✨ 支持手机/电脑访问，刷新可重新玩～")