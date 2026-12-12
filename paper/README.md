# The short paper

[Read the paper](../WhitePaper.pdf) or inspect [Frontier.tex](Frontier.tex). This is a focused mathematical review of the 70-point result, its computation and the distance to an interval asymptotic. The longer [Report](../Report.md) includes the catalogue analysis and complete dossier.

Run `python -B paper/build.py` with Tectonic available. For an offline build after populating the TeX bundle cache use `python -B paper/build.py --cached`. The source generates its witness figure from the same five masks used in Witness70.lean. The script works in a temporary folder and copies only the finished PDF to the root. For a conventional TeX installation compile Frontier.tex twice from this folder after generating the two inputs. Both generated inputs are shipped. No bibliography service or shell escape is needed.
