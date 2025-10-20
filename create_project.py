import os

# نام پروژه رو اینجا تغییر بده
project_name = "my_project"

# ساختار پوشه‌ها
folders = [
    project_name,
    os.path.join(project_name, "venv"),       # محیط مجازی (بعداً با python -m venv venv بساز)
    os.path.join(project_name, project_name), # کد اصلی پروژه
    os.path.join(project_name, "tests"),      # تست‌ها
    os.path.join(project_name, "data"),       # داده‌ها
    os.path.join(project_name, "docs"),       # مستندات
]

# فایل‌های پایه
files = {
    os.path.join(project_name, "requirements.txt"): "",
    os.path.join(project_name, "README.md"): f"# {project_name}\n\nProject description here.",
    os.path.join(project_name, "setup.py"): "from setuptools import setup, find_packages\n\nsetup(name='my_project', version='0.1', packages=find_packages())",
    os.path.join(project_name, project_name, "__init__.py"): "",
    os.path.join(project_name, project_name, "main.py"): "def main():\n    print('Hello from main!')\n\nif __name__ == '__main__':\n    main()",
    os.path.join(project_name, project_name, "utils.py"): "# Utility functions go here\n",
    os.path.join(project_name, "tests", "__init__.py"): "",
    os.path.join(project_name, "tests", "test_main.py"): "def test_example():\n    assert 1 + 1 == 2\n",
}

# ساخت پوشه‌ها
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# ساخت فایل‌ها
for filepath, content in files.items():
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

print(f"✅ پروژه '{project_name}' ساخته شد!")
