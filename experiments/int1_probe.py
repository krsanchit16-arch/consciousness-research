import ast, os, sys
print(sys.version.split()[0])
for c in ("7bf2d752", "8a96bd81"):
    t = ast.parse(open(f"analyses/{c}.py").read())
    for n in t.body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "DATA":
            d = ast.literal_eval(n.value)
            u = [x[0].split("/")[-1] for x in d]
            print(c, len(d), u[0], u[-1], sum(os.path.exists("sources/data/" + x) for x in u))
