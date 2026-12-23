"""Where do numpy/scipy load from, and does that survive replicate.py's HOME override?"""
import importlib.util, site, sys
print(sys.executable, "usersite:", site.getusersitepackages(), site.ENABLE_USER_SITE)
for m in ("numpy", "scipy"):
    s = importlib.util.find_spec(m)
    print(m, s.origin if s else "NOT INSTALLED")
