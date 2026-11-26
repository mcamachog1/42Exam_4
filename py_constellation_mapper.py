def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:
	output: list[str] = []
	matrix = []
	for i in range(dim):
		row: list[int] = []
		for j in range(dim):
			row.append(0)
		matrix.append(row)

	for i in range(len(stars)):
		x, y = stars[i]
		try:
			matrix[x][y] = 1
		except IndexError:
			pass

	for i in range(dim):
		mystr = ''
		for j in range(dim):
			if matrix[i][j]:
				mystr += '*'
			else:
				mystr += '.'
		output.append(mystr)

	return output
	

		



def main() -> None:
	print(constellation_mapper([(0, 0), (1, 1), (2, 2)], 3))
	print(constellation_mapper([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)], 3))
	print(constellation_mapper([], 2))
	print(constellation_mapper([(0, 0), (0, 0), (1, 1)], 2))
	print(constellation_mapper([(0, 0), (5, 5)], 3))
	print(constellation_mapper([(1, 0), (1, 1), (1, 2)], 3))

main()