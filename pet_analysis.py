import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# =====================================================================
# 1. 設定時間點與模擬數據 (時間點固定為 0 到 60 分鐘，確保數據連貫)
# =====================================================================
time_points = np.array([0, 2, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 60])
np.random.seed(42)

nc_suv = 1.4 * (1 - np.exp(-0.08 * time_points)) + np.random.normal(
    0, 0.03, len(time_points)
)
ad_suv = 0.8 * (1 - np.exp(-0.06 * time_points)) + np.random.normal(
    0, 0.03, len(time_points)
)
nc_suv = np.maximum(0, nc_suv)
ad_suv = np.maximum(0, ad_suv)

# =====================================================================
# 2. 進階生醫數據分析：計算葡萄糖代謝損失百分比 (Percentage Loss)
# =====================================================================
# 臨床公式：損失百分比 = ((健康組 SUV - 阿茲海默組 SUV) / 健康組 SUV) * 100
with np.errstate(divide="ignore", invalid="ignore"):
    loss_percentage = ((nc_suv - ad_suv) / nc_suv) * 100
    loss_percentage[0] = 0  # 剛注射時（第 0 分鐘）設定為 0% 損失

# 整合進 DataFrame 並重新儲存 CSV
df = pd.DataFrame(
    {
        "Time_Minutes": time_points,
        "NC_Group_SUV": nc_suv,
        "AD_Group_SUV": ad_suv,
        "Glucose_Loss_Percentage": loss_percentage,
    }
)
df.to_csv("PET_FDG_Brain_Metadata.csv", index=False)

# =====================================================================
# 3. 臨床核心數據計算與列印
# =====================================================================
print("\n" + "=" * 50)
print("🧠 阿茲海默症大腦海馬迴葡萄糖代謝損失報告 🧠")
print("=" * 50)

# 計算大腦示蹤劑達到穩定飽和期 (30-60分鐘) 的平均損失率
stable_phase_df = df[df["Time_Minutes"] >= 30]
avg_loss_stable = stable_phase_df["Glucose_Loss_Percentage"].mean()

print(f"📊 臨床診斷黃金期 (30 - 60 分鐘) 的詳細數據：")
for index, row in stable_phase_df.iterrows():
    print(
        f"⏱️ 第 {int(row['Time_Minutes'])} 分鐘 -> 代謝損失率: {row['Glucose_Loss_Percentage']:.2f}%"
    )

print("-" * 50)
print(
    f"🚨 【核心診斷結論】:\n   該阿茲海默症患者的海馬迴區域，"
    f"葡萄糖代謝率相較於健康對照組，\n   平均發生了高達 【{avg_loss_stable:.2f}%】 的顯著萎縮與功能喪失！"
)
print("=" * 50 + "\n")

# =====================================================================
# 4. 繪製更新版圖表：雙子星對比圖 (上方看趨勢，下方看損失)
# =====================================================================
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 8), sharex=True)

# 上圖：動力學曲線 (原來的圖)
ax1.plot(
    df["Time_Minutes"],
    df["NC_Group_SUV"],
    "go-",
    label="Normal Control (Healthy)",
    linewidth=2,
)
ax1.plot(
    df["Time_Minutes"],
    df["AD_Group_SUV"],
    "ro-",
    label="Alzheimer's Disease (AD)",
    linewidth=2,
)
ax1.set_title("Brain PET Imaging: Dynamic FDG Uptake & Metabolic Loss Analysis")
ax1.set_ylabel("Standardized Uptake Value (SUV)")
ax1.grid(True, linestyle="--", alpha=0.6)
ax1.legend()

# 下圖：全新增加的代謝損失率曲線
ax2.plot(
    df["Time_Minutes"],
    df["Glucose_Loss_Percentage"],
    "mo--",
    label="Glucose Metabolism Loss %",
    linewidth=2,
)
ax2.axhline(
    avg_loss_stable,
    color="r",
    linestyle=":",
    label=f"Avg Loss in Stable Phase ({avg_loss_stable:.1f}%)",
)
ax2.set_xlabel("Time After Injection (Minutes)")
ax2.set_ylabel("Metabolic Loss Percentage (%)")
ax2.grid(True, linestyle="--", alpha=0.6)
ax2.legend()

plt.tight_layout()
plt.savefig("pet_fdg_loss_analysis.png", dpi=300)
print("✅ 全新「代謝損失對比圖表」已成功儲存: pet_fdg_loss_analysis.png")
plt.show()
