import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import time

# --- ページ設定 ---
st.set_page_config(page_title="ジャーク制御エレベーター", layout="wide")

st.title("🎢 究極のエレベーター体験シミュレーター")
st.write("「ガックン」とならない快適な加速（ジャーク制御）を体験しよう。")

# --- 1. サイドバーで設定 ---
with st.sidebar:
    st.header("パラメータ設定")
    max_acc = st.slider("最大加速度 (m/s²)", 0.5, 5.0, 2.0, step=0.5)
    max_jerk = st.slider("ジャーク (衝撃の強さ)", 0.5, 10.0, 1.0, step=0.5)
    st.markdown("---")
    start_btn = st.button("🚀 シミュレーション開始")

# --- 2. 物理計算関数 ---
def calculate_motion(max_acc, max_jerk):
    dt = 0.05
    total_time = 6.0
    t_array = np.arange(0, total_time, dt)
    
    pos = np.zeros_like(t_array)
    vel = np.zeros_like(t_array)
    acc = np.zeros_like(t_array)
    
    current_pos = 0.0
    current_vel = 0.0
    current_acc = 0.0
    
    for i in range(1, len(t_array)):
        t = t_array[i]
        
        target_acc = 0.0
        if t < 2.0:
            target_acc = max_acc
        elif t > 4.0:
            target_acc = -max_acc
        
        diff = target_acc - current_acc
        max_change = max_jerk * dt
        
        if abs(diff) > max_change:
            change = np.sign(diff) * max_change
        else:
            change = diff
            
        current_acc += change
        current_vel += current_acc * dt
        current_pos += current_vel * dt
        
        pos[i] = current_pos
        vel[i] = current_vel
        acc[i] = current_acc
        
    return t_array, pos, vel, acc

# --- 3. アニメーション実行 ---
if start_btn:
    t_data, pos_data, vel_data, acc_data = calculate_motion(max_acc, max_jerk)
    max_pos_val = np.max(pos_data) * 1.1
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("エレベーター")
        elevator_box = st.empty()
        
    with col2:
        st.subheader("リアルタイムグラフ")
        graph_box = st.empty()

    for i in range(len(t_data)):
        # エレベーター描画
        fig_ele, ax_ele = plt.subplots(figsize=(3, 6))
        rect = plt.Rectangle((0.3, pos_data[i]), 0.4, 1.0, color='orange', alpha=0.8)
        ax_ele.add_patch(rect)
        ax_ele.set_xlim(0, 1)
        ax_ele.set_ylim(0, max_pos_val + 2)
        ax_ele.set_xticks([])
        ax_ele.set_title(f"高さ: {pos_data[i]:.2f} m")
        ax_ele.grid(axis='y', linestyle='--')
        elevator_box.pyplot(fig_ele)
        plt.close(fig_ele)
        
        # グラフ描画
        fig_graph, (ax1, ax2) = plt.subplots(2, 1, figsize=(6, 6), sharex=True)
        ax1.plot(t_data[:i+1], vel_data[:i+1], color='green')
        ax1.set_ylim(-1, max_acc * 3)
        ax1.set_ylabel("速度 (m/s)")
        ax1.grid(True)
        
        ax2.plot(t_data[:i+1], acc_data[:i+1], color='red')
        ax2.set_xlim(0, 6)
        ax2.set_ylim(-max_acc*1.2, max_acc*1.2)
        ax2.set_ylabel("加速度 (m/s²)")
        ax2.set_xlabel("時間 (s)")
        ax2.grid(True)
        
        graph_box.pyplot(fig_graph)
        plt.close(fig_graph)
        time.sleep(0.02)
else:
    st.info("👈 左のサイドバーで「シミュレーション開始」を押してください。")