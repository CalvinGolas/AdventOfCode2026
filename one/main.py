# This is a sample Python script.

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.


def sort_packages(file_name):
    sorted_packages = {}
    with open(file_name, "r") as f:
        for l in f.readlines():
            sorted_packages[l.strip()] = sorted_packages.get(l.strip(), 0) + 1

    key_product = 1
    for i in range(3):
        key = min(sorted_packages, key=sorted_packages.get)
        key_product = key_product * int(key)
        sorted_packages.pop(key)
    print(key_product)

if __name__ == '__main__':
    sort_packages('input.txt')

