import os
os.getcwd()

def solve_part1(lines):
    total_sum = 0

    def try_ops(nums, target, index, current):
        if index == len(nums):
            return current == target

        if try_ops(nums, target, index + 1, current + nums[index]):
            return True

        if try_ops(nums, target, index + 1, current * nums[index]):
            return True
        return False

    for line in lines:
        if not line.strip():
            continue
        l, r = line.split(":")
        target = int(l)
        nums = list(map(int, r.split()))
        if try_ops(nums, target, 1, nums[0]):
            total_sum += target

    return total_sum

with open("/home/teodora/Downloads/advent_7.txt") as file:
    lines = [line.strip() for line in file]
print(solve_part1(lines))

