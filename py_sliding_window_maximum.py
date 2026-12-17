def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
	max_list = []
	if len(nums) < k or k == 0:
		return []
	
	for i in range(len(nums)):
		if len(nums[i:i + k]) < k:
			break
		max_list.append(get_max(nums[i:i + k]))
	return max_list

def get_max(l: list[int]) -> int:
	max = -999
	for i in range(len(l)):
		if l[i] > max:
			max = l[i]
	return max

def main():
	print(
		sliding_window_maximum([1, 2, 3], 0)
	)

main()