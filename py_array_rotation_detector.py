def array_rotation_detector(arr1: list, arr2: list) -> bool:
	rotated = arr1 + arr1
	size = len(arr1)
	if len(arr1) != len(arr2):
		return False
	if len(arr1) == 0 and len(arr2) == 0:
		return True
	for i in range(2 * size):
		if rotated[i:size + i] == arr2:
			return True
	return False

def main() -> None:
	print("Expected: True")
	print(array_rotation_detector([1,2,3], [3,1,2]))
	print("Expected: True")	
	print(array_rotation_detector([1, 2, 3, 4, 5], [5, 1, 2, 3, 4]))
	print("Expected: False")		
	print(array_rotation_detector([1, 2, 3], [3, 2, 1]))
	print("Expected: True")	
	print(array_rotation_detector([], []))
	print("Expected: False")		
	print(array_rotation_detector([1, 2], [1, 2, 3]))	

main()