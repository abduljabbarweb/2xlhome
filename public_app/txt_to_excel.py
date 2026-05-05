import os
import pandas as pd

# Folder containing text files
folder_path = "D:\Downloads\images_xl"   # Change this to your folder path
output_file = "merged_texts.xlsx"

# Create a writer to save multiple sheets
with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            file_path = os.path.join(folder_path, filename)
            
            # Read file content
            with open(file_path, "r", encoding="utf-8") as f:
                lines = f.readlines()
            
            # Put into DataFrame (one line per row)
            df = pd.DataFrame(lines, columns=["Content"])
            
            # Sheet name = filename without extension
            sheet_name = os.path.splitext(filename)[0][:31]  # Excel allows max 31 chars
            df.to_excel(writer, sheet_name=sheet_name, index=False)

print(f"✅ All text files merged into {output_file}")
