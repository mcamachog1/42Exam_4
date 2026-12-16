def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
	independents = []
	
	# Inicializar
	for key, value in packages.copy().items():
		if value == []:
			independents.append(key)
			del packages[key]
	independents.sort()

	# Si no hay paquetes independientes
	if len(independents) == 0:
		return []

	while len(packages) != 0:
		flag = 0
		temp = []
		for key, value in packages.copy().items():
			if contains_all(value, independents):
				temp.append(key)
				del packages[key]
				flag = 1
		temp.sort()
		independents.extend(temp)
		if flag == 0:
			break
	return independents

def contains_all(l1: list, l2: list) -> bool:
    for item in l1:
        if item not in l2:
            return False
    return True

def main():
	print (package_dependency_resolver(
		{"app": ["database"], "database": ["driver"], "driver": []}))
	print (package_dependency_resolver({"A": [], "B": ["A"], "C": ["A", "B"]}))

	print(package_dependency_resolver({}))
	print(package_dependency_resolver({"X": ["Y"], "Y": ["X"]}))

	print(package_dependency_resolver({"web": [], "api": [], "frontend": ["web"], "backend": ["api"]}))

	print(package_dependency_resolver({"fabric": ["sql"], "web": [], "api": [], "frontend": ["web"], "backend": ["api"]}))	
	print(package_dependency_resolver({"snowflake":["sql"], "fabric": ["sql"], "web": [], "frontend": ["api"], "backend": ["api"]}))		
main()