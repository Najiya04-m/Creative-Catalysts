import sys
import os

def refine_code(input_file, output_file=None):
    if not os.path.exists(input_file):
        print("File not found.")
        return

    with open(input_file, "r", encoding="utf-8") as f:
        lines = f.readlines()

    refined_lines = []
    blank_count = 0

    for line in lines:
        stripped = line.rstrip()

        if stripped == "":
            blank_count += 1
            if blank_count > 1:
                continue
        else:
            blank_count = 0

        refined_lines.append(stripped + "\n")

    if output_file is None:
        output_file = input_file

    with open(output_file, "w", encoding="utf-8") as f:
        f.writelines(refined_lines)

    print(f"Code refined successfully → {output_file}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python coderefine.py <input_file> [output_file]")
    else:
        input_path = sys.argv[1]
        output_path = sys.argv[2] if len(sys.argv) > 2 else None
        refine_code(input_path, output_path)
