nums = [3, 1, 2]
print(nums[-1])
print(nums[0:2])
nums.sort()
print(nums)

counts = {"ERROR": 2, "INFO": 5}
print(counts["INFO"])
counts["WARN"] = 1
counts["ERROR"] += 1
print(counts)
print(counts.get("DEBUG", 0))
print(len(counts))
