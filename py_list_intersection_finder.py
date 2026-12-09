def list_intersection_finder(lists: list[list[int]]) -> list[int]:
	size = len(lists)
	sets = []
	result = set([])
	for i in range(size):
		sets.append(set(lists[i]))
	for i in range(size):
		if len(result) == 0:
			result = sets[i]
		result = result.intersection(sets[i])
	return (list(result))




def main():
	# my_list = [[1,2], [0,1,2,3], [2,3,4]]
	# print(list_intersection_finder(my_list))
	print(
		list_intersection_finder([[5]])
	)

main()