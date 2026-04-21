import argparse
import glob
import sys

def main():
    parser = argparse.ArgumentParser(prog="cat", add_help=False)
    parser.add_argument("-n", action="store_true") # Number all lines
    parser.add_argument("-b", action="store_true") # Number non-blank lines
    parser.add_argument("files", nargs="*")        # Catch all file arguments
    
    args = parser.parse_args()
    line_count = 1

    # Handle wildcard expansion manually for safety
    file_list = []
    for pattern in args.files:
        expanded = glob.glob(pattern)
        if expanded:
            file_list.extend(expanded)
        else:
            file_list.append(pattern)

    for path in file_list:
        try:
            with open(path, "r") as f:
                for line in f:
                    is_blank = not line.strip()
                    
                    # -b numbers only non-blank lines
                    if args.b:
                        if not is_blank:
                            print(f"{line_count:>6}\t{line}", end="")
                            line_count += 1
                        else:
                            print(line, end="")
                    
                    # -n numbers every single line
                    elif args.n:
                        print(f"{line_count:>6}\t{line}", end="")
                        line_count += 1
                    
                    # Standard cat output
                    else:
                        print(line, end="")
        except FileNotFoundError:
            print(f"cat: {path}: No such file or directory", file=sys.stderr)

if __name__ == "__main__":
    main()