
def main():
    n, target = map(int, input().split())
    nums = list(map(int, input().split()))

    seen = {}

    for i in range(n):

        complement = target - nums[i]

        if complement in seen:

            first_index = seen[complement]

            print([first_index, i])
            return

        seen[nums[i]]=i

        


if __name__ == "__main__":
    main()
