import sys
import subprocess
import re

FILE_PATH = "/etc/nixos/nixium.nix" # This specifies the file path (I have updated this to be nixium.nix so that it looks better). You will have to make "nixium.nix" in the same directory as your configuration.nix (as specified in the readme.md), and then include it into your main configuration file.


def read_file():
    with open(FILE_PATH, "r") as f:
        return f.read()


def write_file(content):
    with open(FILE_PATH, "w") as f:
        f.write(content)


def get_packages(content):
    match = re.search(r"\[(.*?)\]", content, re.DOTALL)
    if not match:
        return []
    return re.findall(r"\b[a-zA-Z0-9._+-]+\b", match.group(1))


def write_packages(content, packages):
    pkg_block = "\n    ".join(packages)
    new_content = f"""{{ pkgs, ... }}:

{{
  environment.systemPackages = with pkgs; [
    {pkg_block}
  ];
}}
"""
    return new_content


def rebuild():
    subprocess.run(["sudo", "nixos-rebuild", "switch"])


def install(pkg):
    content = read_file()
    packages = get_packages(content)

    if pkg in packages:
        print(f"{pkg} already installed.")
        return

    packages.append(pkg)
    write_file(write_packages(content, packages))
    print(f"Installed {pkg}, rebuilding system...")
    rebuild()


def remove(pkg):
    content = read_file()
    packages = get_packages(content)

    if pkg not in packages:
        print(f"{pkg} not found.")
        return

    packages.remove(pkg)
    write_file(write_packages(content, packages))
    print(f"Removed {pkg}, rebuilding system...")
    rebuild()


def list_pkgs():
    content = read_file()
    packages = get_packages(content)

    for p in packages:
        print(p)


def main():
    if len(sys.argv) < 2:
        print("Usage: nixium [-i pkg] [-r pkg] [-l]")
        return

    cmd = sys.argv[1]

    if cmd == "-i":
        install(sys.argv[2])
    elif cmd == "-r":
        remove(sys.argv[2])
    elif cmd == "-l":
        list_pkgs()
    else:
        print("Unknown command")


if __name__ == "__main__":
    main()
