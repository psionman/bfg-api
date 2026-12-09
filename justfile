package_name := `basename $(pwd)`
script := "uv run src/manage.py runserver 0.0.0.0:8000"

show:
    @echo "package_name: {{package_name}}"

import? '/home/jeff/.config/just/dev-packages.just'

start-server:
    uv run src/manage.py runserver 0.0.0.0:8000

deploy:
    git pull
    uv sync
    sudo systemctl restart bidforgame
    sleep 2
    sudo systemctl status bidforgame

test-new-board:
    uv run tests/test_new_board.py
