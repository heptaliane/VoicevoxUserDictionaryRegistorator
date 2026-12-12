.PHONY: run format

run:
	@uv run streamlit run main.py

format:
	@uv run black .
	@uv run isort .
