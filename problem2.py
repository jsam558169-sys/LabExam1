def method(arr):
    numer = len(arr)
    iteration = 1
    for kaon in range(numer):
        swapped = False
        for tulog in range(0, numer - kaon - 1):
            print(f"Items compared: [{arr[tulog]}, {arr[tulog + 1]}]", end=" ")
            if arr[tulog] > arr[tulog + 1]:
                arr[tulog], arr[tulog + 1] = arr[tulog + 1], arr[tulog]
                swapped = True
                print(f"➔ swapped {arr}")
            else:
                print("➔ not swapped")
        if swapped:
            print(f"Iteration #{iteration} {arr}")
            iteration += 1
    print(f"Output values = {arr}")

input_values = list(
    map(int, input("Input values: ").split()))
method(input_values)