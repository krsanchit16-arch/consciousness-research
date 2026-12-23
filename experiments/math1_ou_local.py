# Runs analyses/de55e7db.py on the local copies in sources/data/ (named med_*).
src = open("analyses/de55e7db.py").read()
exec(src.replace('"data/" + name', '"sources/data/med_" + name'))
