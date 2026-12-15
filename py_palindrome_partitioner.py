def palindrome_partitioner(s: str) -> int:
	return cuts_for_palindrome(s)

def is_palindrome(s: str) -> bool:
	return s == s[::-1]
	
def cuts_for_palindrome(s: str) -> int: 
	best = len(s) - 1
	if is_palindrome(s):
		return 0
	for i in range(1, len(s)):
		if not is_palindrome(s[:i]):
			continue
		cuts = 1 + cuts_for_palindrome(s[i:])
		if cuts < best:
			best = cuts
	return best


def main():
	print(
		palindrome_partitioner("abc")
	)

main()