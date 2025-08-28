import re

def s(x):
	if x[-1]=="*":
		return r(x[:-1])
	if x in graph.keys():
		return graph[x][0]
	else:
		return x

def sInv(v):
	return [e for e in graph.keys() if s(e)==v]

def r(x):
	if x[-1]=="*":
		return s(x[:-1])
	if x in graph.keys():
		return graph[x][1]
	else:
		return x

def simplify(p):
	for j in range(len(p)-1,-1,-1):
		path=p[j]
		for i in range(len(path)-1,1,-1):
			if r(path[i-1])!=s(path[i]):
				del p[j]
				break
			elif path[i].replace("*","") not in graph.keys():
				del path[i]
			elif path[i-1].replace("*","") not in graph.keys():
				del path[i-1]
			elif path[i-1][-1]=="*" and path[i][-1]!="*":
				if path[i-1][:-1]==path[i]:
					path[i-1]=r(path[i])
					del path[i]
				else:
					del p[j]
					break
	return p

def realGenerators(generators):
	out=[]
	holding=[simplify(gen) for gen in generators]
	while len(holding)!=0:
		#print(holding)
		temp=holding[0]
		holding=holding[1:]
		real=True
		if(temp==''):
			continue
		for path in temp:
			if path[-1][-1]=="*":
				real=False
				for e in sInv(r(path[-1])):
					holding+=[simplify([(path+[e]) for path in temp])]
		if(real):
			out+=[temp]
	return out

def remove_empty_strings(arr):
	if('' in arr):
		arr.remove('')
	return arr

def process(generators):
	split_sums=[p.replace("+","`+").replace("-","`-").split("`") for p in generators]
	#print(split_sums)
	processed=[[re.split("`",re.sub("([a-zA-Z])",r"`\g<1>",path)) for path in paths] for paths in split_sums]
	#print(processed)
	return processed

def unprocess(generators):
	return remove_empty_strings([re.sub("^[+-]","","".join(["".join(p) for p in gen])) for gen in generators])


def findRealGenerators(generators):
	return unprocess(realGenerators(process(generators)))

graph={'e':['v','w'],
    'f':['v','v']}

print(findRealGenerators(["v+e*"]))