while True:
    is_no = False
    input_str = input()
    if input_str == ".":
        break

    paren_list = []

    for s in input_str:
        if s in "()[]":
            paren_list.append(s)

    try:
        if paren_list[0] in "])":
            print("no")
            continue
    except IndexError:
        print("yes")
        continue

    if len(paren_list) % 2 == 1:
        print("no")
        continue

    idx = 0
    prev = ""
    try:
        while True:
            if len(paren_list) == 0:
                break
            now = paren_list[idx]
            if (prev == "(" and now == "]") or (prev == "[" and now == ")"):
                break
            if (prev == "(" and now == ")") or (prev == "[" and now == "]"):
                del paren_list[idx - 1]
                del paren_list[idx - 1]
                idx -= 2
                prev = ""
                if idx < 0:
                    idx = 0
                continue
            idx += 1
            prev = now

        if len(paren_list) == 0:
            print("yes")
        else:
            print("no")
    except IndexError:
        print("no")