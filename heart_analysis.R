# 1. Load the core biomedical data toolbox
library(tidyverse)

# 2. Load the heart dataset safely
if (file.exists("heart_disease.csv")) {
  df <- read_csv("heart_disease.csv")
  print("✅ R language successfully loaded heart data!")
  
  # 3. Convert target to a factor using the exact column name
  df_clean <- df |> 
    mutate(`Heart Disease Status` = as.factor(`Heart Disease Status`))

  # 4. Generate high-quality academic plot using ggplot2
  ggplot(data = df_clean, aes(x = Age, y = `Cholesterol Level`, color = `Heart Disease Status`)) +
    geom_jitter(alpha = 0.5, size = 1.5, width = 0.3) +
    scale_color_manual(values = c("0" = "#4A90E2", "1" = "#D0021B"),
                       labels = c("Healthy (0)", "Heart Disease (1)")) +
    theme_minimal() +
    labs(
      title = "Biomedical Analysis: Cholesterol Levels vs Age in Heart Patients",
      x = "Patient Age (Years)",
      y = "Serum Cholesterol (mg/dL)",
      color = "Clinical Status"
    ) +
    theme(
      plot.title = element_text(face = "bold", size = 14, margin = margin(b=10)),
      axis.title = element_text(size = 12)
    )

  # 5. Automatically save the plot to your workspace
  ggsave("heart_cholesterol_plot.png", width = 10, height = 6, dpi = 300)
  print("📸 Academic plot successfully saved as heart_cholesterol_plot.png!")

} else {
  print("❌ Cannot find heart.csv! Please verify your file name in the sidebar.")
}
