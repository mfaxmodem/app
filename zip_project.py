import os
import zipfile
from datetime import datetime

def zip_project():
    # نام فایل خروجی با تاریخ و ساعت
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    zip_filename = f"TalentGarden_Backend_{timestamp}.zip"
    
    # پوشه‌هایی که نباید زیپ شوند (جانک فایل‌ها)
    EXCLUDE_DIRS = {
        'venv', 
        '.git', 
        '__pycache__', 
        'postgres_data', 
        'staticfiles',
        '.idea',
        '.vscode'
    }
    
    # پسوندهایی که نباید زیپ شوند
    EXCLUDE_EXTENSIONS = {'.pyc', '.pyo', '.log', '.zip'}

    print(f"🚀 Starting backup: {zip_filename} ...")
    
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk('.'):
            # حذف پوشه‌های ممنوعه از لیست پیمایش
            dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
            
            for file in files:
                file_path = os.path.join(root, file)
                _, ext = os.path.splitext(file)
                
                # فیلتر کردن فایل‌های ممنوعه
                if ext in EXCLUDE_EXTENSIONS or file == zip_filename:
                    continue
                
                # اضافه کردن فایل به زیپ
                print(f"  Adding: {file_path}")
                zipf.write(file_path, arcname=file_path)

    print(f"\n✅ Backup created successfully: {zip_filename}")
    print("Files excluded: venv, db data, git, cache")

if __name__ == "__main__":
    zip_project()
