#importing sys
import sys
# defing main
def main():
    image = check_argv()
    print(image)

# defining check argv
def check_argv():
    if len(sys.argv) < 2:
        sys.exit("Too few arguments")
    elif len(sys.argv) > 2:
        sys.exit('Too many arguments')
    # storing and lowercase sys.argv in a variable
    filename = sys.argv[1].lower()
    if filename.endswith((".jpg", ".jpeg", ".png")):
        return f'Inspecting {sys.argv[1]}'
    else:
        sys.exit('Invalid argument')

if __name__=="__main__":
    main()