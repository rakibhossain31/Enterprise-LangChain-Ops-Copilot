.PHONY: setup demo api dashboard test evaluate monitor docker

setup:
	pip install -r requirements.txt

demo:
	python scripts/run_demo.py

api:
	PYTHONPATH=src uvicorn enterprise_langchain_copilot.api.main:app --host 0.0.0.0 --port 8000 --reload

dashboard:
	PYTHONPATH=src streamlit run dashboards/streamlit_dashboard.py

test:
	pytest -q

evaluate:
	python scripts/evaluate_rag.py

monitor:
	python scripts/monitor_queries.py

docker:
	docker compose up --build
