import os

images_path = "./change_before"

for filename in os.listdir(images_path):
    if filename.endswith(".png"):
        old_path = os.path.join(images_path, filename)
        new_filename = filename.replace("tile", "run_left")
        new_path = os.path.join(images_path, new_filename)
        os.rename(old_path, new_path)
        print(f"Renamed '{old_path}' to '{new_path}'")
    else:
        print(f"Skipped non-PNG file: {filename}")