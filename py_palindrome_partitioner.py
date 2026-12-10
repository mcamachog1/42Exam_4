def palindrome_partitioner(s: str) -> int:
	size = len(s)
	cuts = 0
	i = 0

	if is_palindrome(s):
		return cuts

	# breakpoint()
	while i < size:
		index, tail =  first_palindrome(s)
		if index == (size - 1):
			if len(tail) == 1:
				cuts += 1
			return cuts
		elif index < (size - 1):
			cuts += 1
			i = 0
			s = tail
			size = len(s)

	return cuts


def first_palindrome(str_in: str) -> tuple[int, str]:
	# breakpoint()
	size = len(str_in)
	if is_palindrome(str_in):
		return (size - 1, str_in)
	for i in range(size):
		str_head = str_in[:-(i + 1)]
		if not is_palindrome(str_head):
			continue
		else:
			tail_index = size - i - 1
			str_tail = str_in[tail_index:]
			break
	return tail_index, str_tail


def is_palindrome(s: str) -> bool:
	size = len(s)
	# print (f"\n{s}\n")
	if size == 1 or size == 0:
		return True
	if size == 2:
		if s[0] == s[1]:
			return True
		else:
			return False
	if s[0] != s[size - 1]:
		return False
	return is_palindrome(s[1:-1])
	

def main():
	print(
		palindrome_partitioner("aaba")
	)

main()