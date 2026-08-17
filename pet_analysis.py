import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. 設定時間點：模擬注射後 0 到 60 分鐘的追蹤 (共 13 個時間點)
time_points = np.array([0, 2, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 60])

# 2. 模擬生成 PET 臨床動態數據 (海馬迴 Hippocampus 的 FDG 代謝曲線)
np.random.seed(42)

# 健康對照組 (Normal Control)：大腦正常利用葡萄糖，攝取值持續維持高檔
nc_suv = 1.4 * (1 - np.exp(-0.08 * time_points)) + np.random.normal(
    0, 0.03, len(time_points)
)
# 阿茲海默組 (Alzheimer's Disease)：海馬迴萎縮導致葡萄糖代謝率顯著低下 (Hypometabolism)
ad_suv = 0.8 * (1 - np.exp(-0.06 * time_points)) + np.random.normal(
    0, 0.03, len(time_points)
)

# 確保數值不會小於 0 (剛注射時為 0)
nc_suv = np.maximum(0, nc_suv)
ad_suv = np.maximum(0, ad_suv)

# 3. 整合為 DataFrame 並儲存至當前資料夾
df = pd.DataFrame(
    {"Time_Minutes": time_points, "NC_Group_SUV": nc_suv, "AD_Group_SUV": ad_suv}
)

csv_filename = "PET_FDG_Brain_Metadata.csv"
df.to_csv(csv_filename, index=False)
print(f"✅ 成功生成並儲存資料集至 bristol bio practice: {csv_filename}")

# 4. 繪製動態 PET 示蹤劑動力學曲線 (Kinetic Curve)
plt.figure(figsize=(8, 5))
plt.plot(
    df["Time_Minutes"],
    df["NC_Group_SUV"],
    "go-",
    label="Normal Control (Healthy)",
    linewidth=2,
)
plt.plot(
    df["Time_Minutes"],
    df["AD_Group_SUV"],
    "ro-",
    label="Alzheimer's Disease (AD)",
    linewidth=2,
)

# 圖表美化
plt.title("Brain PET Imaging: Dynamic FDG Uptake in Hippocampus", fontsize=14)
plt.xlabel("Time After Injection (Minutes)", fontsize=12)
plt.ylabel("Standardized Uptake Value (SUV)", fontsize=12)
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend(fontsize=11)

# 儲存與顯示圖表
img_filename = "pet_fdg_kinetic_curves.png"
plt.savefig(img_filename, dpi=300)
print(f"✅ 成功生成分析圖表至 bristol bio practice: {img_filename}")
plt.show()