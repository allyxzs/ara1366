.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1366 demo
grafico:
	./bin/ara1366 grafico assets/grafico.svg
serve:
	./bin/ara1366 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1366 grafico .grafico-check.svg
	diff assets/grafico.svg .grafico-check.svg
	rm -f .grafico-check.svg
	./bin/ara1366 demo > /dev/null
	./bin/ara1366 guide exemplo/festas.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
