.PHONY: build run dev test

IMAGE_NAME=adk-tw-reservoir
PORT=8000

build:
	docker build -t $(IMAGE_NAME) .

run:
	docker run -p $(PORT):$(PORT) --env-file .env $(IMAGE_NAME)

dev:
	# Starts the ADK Web UI locally
	adk web tw_reservoir --port $(PORT) --host 0.0.0.0 --reload_agents

test:
	# Run tests if available
	python -m unittest discover -s tests
