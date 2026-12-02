path_base = ["o", "y", "g", "b", "v", "r"]

def construct_distances():
    d_map = {}
    for i in range(6):
        c = path_base.pop(0)
        path_base.append(c)
        d_map.setdefault(c, {})
        for j in range(6):
            d_map[c][path_base[j]] = j + 1
    return d_map

def fulminating_farmland(d_map, file_name):
    dist_sum = 0
    with open(file_name, "r") as f:
        test_path = "r" + f.read().strip()
        test_path = reconstruct_command(test_path)
        print(f"Travelling path: {test_path}")
        for i in range(len(test_path) - 1):
            # print(f"Evaluating {test_path[i]} -> {test_path[i + 1]}: {dist_map[test_path[i]][test_path[i + 1]]}")
            dist_sum = dist_sum + dist_map[test_path[i]][test_path[i + 1]]

    print(f"Dist sum {dist_sum}")

def reconstruct_command(command: str) -> str:
    c_list = list(command)
    optimized_list = []
    for c in reversed(path_base):
        while c in c_list:
            c_list.remove(c)
            optimized_list.append(c)
    return "".join(optimized_list)

if __name__ == '__main__':
    dist_map = construct_distances()
    fulminating_farmland(dist_map, "input-2.txt")
