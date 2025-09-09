import os
import shutil
import argparse


def copy_file(file_path, dest_root):
    try:
        # отримати розширення файлу 
        _, ext = os.path.splitext(file_path)
        ext = ext[1:].lower() if ext else "no_extension"

        # створюємо піддиректорію для цього типу файлів
        target_dir = os.path.join(dest_root, ext)
        os.makedirs(target_dir, exist_ok=True)

        # копіюємо файл
        shutil.copy2(file_path, target_dir)
        print(f"Файл {file_path} → {target_dir}")

    except Exception as e:
        print(f"Помилка при копіюванні {file_path}: {e}")


def process_directory(source_dir, dest_root):
    try:
        for item in os.listdir(source_dir):
            item_path = os.path.join(source_dir, item)

            if os.path.isdir(item_path):
                # рекурсивно обходимо піддиректорію
                process_directory(item_path, dest_root)
            elif os.path.isfile(item_path):
                # копіюємо файл
                copy_file(item_path, dest_root)

    except Exception as e:
        print(f"Помилка доступу до {source_dir}: {e}")


def main():
    parser = argparse.ArgumentParser(description="Рекурсивне копіювання та сортування файлів за розширеннями")
    parser.add_argument("source_dir", help="Шлях до вихідної директорії")
    parser.add_argument("dest_dir", nargs="?", default="dist", help="Шлях до директорії призначення (за замовчуванням: dist)")

    args = parser.parse_args()

    source_dir = args.source_dir
    dest_dir = args.dest_dir

    if not os.path.exists(source_dir):
        print(f"Помилка: директорія {source_dir} не існує")
        return

    os.makedirs(dest_dir, exist_ok=True)
    process_directory(source_dir, dest_dir)
    print(f"\n Копіювання завершено. Файли знаходяться у {dest_dir}")


if __name__ == "__main__":
    main()
