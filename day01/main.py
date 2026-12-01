import math
def get_dir_from_input(filepath: str) -> dict:
    itemdict = dict()
    with open(filepath, 'r') as f:
        for l in f.readlines():
            item = l.strip()
            if item not in itemdict:
                itemdict[item] = 1
            itemdict[item] += 1
    return {k: v for k, v in sorted(itemdict.items(), key=lambda item: item[1])}

def main() -> None: 
    i = get_dir_from_input('input.txt')    
    x = list(i.keys())[-3:]
    x = list(map(int, x))
    print(math.prod(x))

if __name__ == "__main__":
    main()