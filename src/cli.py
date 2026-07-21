import core
import argparse

def main():
    parser = argparse.ArgumentParser(description = "STEGNOS CLI")
    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-o", "--output", default=None)

    parser.add_argument("--mode", choices=["LSB, seed"], default="LSB", help="Choose the cripto method")

    args = parser.parse_args()
    print(args.input, args.output, args.mode)

    #decrypt
    if args.output == None:
        core.decrypt(args.input, args.mode)
    #encrypt (LSB)
    elif args.mode == "LSB":
        core.encrypt(args.input, args.output, args.mode)

if __name__ == "__main__":
    main()