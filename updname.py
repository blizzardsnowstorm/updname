#this was created for linux. I think this might have a logic error on windows
#as windows is case insensitive
#i cant be bothered to make it work for windows im sorry
#i really don't want to boot my windows PC, i prefer it gathers dust
import os
import re
#set to True for safety, set False actually to rename
DRY_RUN = True

def to_lowercase_slug(filename):
    name_part, ext = os.path.splitext(filename)
    name_part = re.sub(r'\s*\[[^\]]+\]$', '', name_part)
    name_part = re.sub(r"['’]s", "s", name_part)
    name_part = re.sub(r"['’]S", "S", name_part)
    name_part = re.sub(r'(?<=[a-z0-9])(?=[A-Z])', ' ', name_part)
    words = re.findall(r'[a-zA-Z0-9]+', name_part)
    clean_title = "".join(word.lower() for word in words)
    return f"{clean_title}{ext.lower()}"
def rename_videos():
    target_extensions = ('.webm', '.mp4', '.mkv')
    files = [f for f in os.listdir('.') if f.lower().endswith(target_extensions) and os.path.isfile(f)]
    if not files:
        print("No matching video files (.webm, .mp4, .mkv) found in this directory.")
        return
    print(f"--- Running in {'DRY RUN' if DRY_RUN else 'LIVE'} mode ---")
    for old_name in files:
        new_name = to_lowercase_slug(old_name)
        if old_name == new_name:
            continue
        if DRY_RUN:
            print(f"Would rename: '{old_name}'\n         --> '{new_name}'\n")
        else:
            if os.path.exists(new_name):
                print(f"SKIPPED: '{new_name}' already exists.")
            else:
                os.rename(old_name, new_name)
                print(f"Renamed: '{old_name}' -> '{new_name}'")

if __name__ == "__main__":
    rename_videos()
