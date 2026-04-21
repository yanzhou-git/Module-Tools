import sys
import os

def count_file(path):
    try:
        with open(path, "rb") as f:
            content = f.read()
    except FileNotFoundError:
        print(f"wc: {path}: No such file")
        return None

    text = content.decode(errors="ignore")

    lines = text.count("\n")
    words = len(text.split())
    bytes_count = len(content)

    return lines, words, bytes_count


def main():
    args = sys.argv[1:]

    show_l = show_w = show_c = False
    files = []

    # parse args
    for arg in args:
        if arg == "-l":
            show_l = True
        elif arg == "-w":
            show_w = True
        elif arg == "-c":
            show_c = True
        else:
            files.append(arg)

    # default: show all
    if not (show_l or show_w or show_c):
        show_l = show_w = show_c = True

    total_l = total_w = total_c = 0
    multiple = len(files) > 1

    for file in files:
        result = count_file(file)
        if result is None:
            continue

        l, w, c = result
        total_l += l
        total_w += w
        total_c += c

        output = []
        if show_l:
            output.append(str(l))
        if show_w:
            output.append(str(w))
        if show_c:
            output.append(str(c))

        output.append(file)
        print(" ".join(output))

    # totals
    if multiple:
        output = []
        if show_l:
            output.append(str(total_l))
        if show_w:
            output.append(str(total_w))
        if show_c:
            output.append(str(total_c))

        output.append("total")
        print(" ".join(output))


if __name__ == "__main__":
    main()