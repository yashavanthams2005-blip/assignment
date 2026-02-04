# QUESTION 1: Message Symmetry Checker
def isSymmetricMessage(s: str) -> bool:
    cleaned = ''.join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]


# QUESTION 2: Inventory ID Gap Detection
def firstMissingPositive(nums: list[int]) -> int:
    n = len(nums)
    
    # Step 1: Replace negatives, zeros, and numbers > n with n+1
    for i in range(n):
        if nums[i] <= 0 or nums[i] > n:
            nums[i] = n + 1
    
    # Step 2: Mark presence using index
    for num in nums:
        num = abs(num)
        if 1 <= num <= n:
            if nums[num - 1] > 0:
                nums[num - 1] = -nums[num - 1]
    
    # Step 3: Find first missing positive
    for i in range(n):
        if nums[i] > 0:
            return i + 1
    
    return n + 1


# QUESTION 3: Network Packet Encoding Optimizer
from itertools import permutations

def maxPacketValue(nums: list[int]) -> int:
    binaries = [bin(x)[2:] for x in nums]  # convert to binary without leading zeros
    max_val = 0
    for perm in permutations(binaries):
        combined = ''.join(perm)
        val = int(combined, 2)
        max_val = max(max_val, val)
    return max_val


# -------------------------------
# Example Runs
if __name__ == "__main__":
    # Q1 Tests
    print(isSymmetricMessage("A man, a plan, a canal: Panama"))  # True
    print(isSymmetricMessage("race a car"))                      # False
    print(isSymmetricMessage(" "))                               # True

    # Q2 Tests
    print(firstMissingPositive([1, 2, 0]))                       # 3
    print(firstMissingPositive([3, 4, -1, 1]))                   # 2
    print(firstMissingPositive([7, 8, 9, 11, 12]))               # 1

    # Q3 Tests
    print(maxPacketValue([1, 2, 3]))                             # 30
    print(maxPacketValue([2, 8, 16]))                            # 1296