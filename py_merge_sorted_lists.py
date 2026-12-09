def merge_sorted_lists(lists: list[list[int]]) -> list[int]:

	result = []

	while not checked_list(lists):
		result.append(get_min(lists))
	return result

def get_min(lists: list[list[int]]) -> int:
	size = len(lists)
	min = 999
	index = 0
	for i in range(size):
		if len(lists[i]) > 0 and lists[i][0] <= min:
			min = lists[i][0]
			index = i
	lists[index].remove(min)
	return min

def checked_list(lists: list[list[int]]):
	for i in range(len(lists)):
		if len(lists[i]) != 0:
			return False
	return True

def main():
	print(merge_sorted_lists([[10], [10], [10]]))


main()