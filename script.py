import os
import sys


TAG_TO_REMOVE = r"{\rENG}"
OUTPUT_SUFFIX = "_sin_rENG"


def clean_srt_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8-sig") as file:
            content = file.read()

        cleaned_content = content.replace(TAG_TO_REMOVE, "")

        directory = os.path.dirname(file_path)
        base_name = os.path.basename(file_path)
        name, extension = os.path.splitext(base_name)
        output_path = os.path.join(directory, f"{name}{OUTPUT_SUFFIX}{extension}")

        with open(output_path, "w", encoding="utf-8-sig") as file:
            file.write(cleaned_content)

        removed_count = content.count(TAG_TO_REMOVE)
        print(f"OK: {base_name}")
        print(f"    Created: {os.path.basename(output_path)}")
        print(f"    Tags removed: {removed_count}\n")
        return True
    except Exception as error:
        print(f"ERROR processing {file_path}: {error}\n")
        return False


def main(arguments):
    if len(arguments) < 2:
        print("Usage: drag one or more .srt files onto this program.")
        input("\nPress Enter to close this window...")
        return 1

    print("Starting subtitle cleanup...\n")
    processed = 0

    for argument in arguments[1:]:
        if os.path.isfile(argument) and argument.lower().endswith(".srt"):
            if clean_srt_file(argument):
                processed += 1
        else:
            print(f"Ignored, not a valid .srt file: {os.path.basename(argument)}\n")

    print(f"Finished. Files processed successfully: {processed}")
    input("\nPress Enter to close this window...")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
