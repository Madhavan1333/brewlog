web: flask db upgrade; flask translate compile; gunicorn brewlog:app
worker: rq worker brewlog-tasks
