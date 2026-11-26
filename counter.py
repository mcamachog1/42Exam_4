#!/usr/bin/env python3

import sys

def main() -> None:
	if len(sys.argv) != 2:
		print("Uso: ./count.py <numero>")
		sys.exit(1)
	try:
		number = int(sys.argv[1])
	except ValueError:
		print("Error: debes introducir un numero positivo")
		sys.exit(1)
	if number <= 0:
		print("Error: debes introducir un numero positivo")
		sys.exit(1)

	for i in range(number):
		print(i+1)

if __name__ == "__main__":
	main()