def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
	return ["A"]


def main():
	print (package_dependency_resolver(
		{"app": ["database"], "database": ["driver"], "driver": []}))


main()