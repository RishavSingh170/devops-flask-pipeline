install:
	python -m pip install --upgrade pip
	pip install -r requirements.txt

run:
	python app/main.py

test:
	pytest -q

docker-build:
	docker build -t devops-flask:dev .
