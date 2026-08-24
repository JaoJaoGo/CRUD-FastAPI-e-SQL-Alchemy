dev:
	uvicorn main:app --reload

prod:
	gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker