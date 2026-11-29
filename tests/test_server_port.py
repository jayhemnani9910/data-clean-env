from unittest.mock import patch

from data_clean_env.server.app import app, main


def test_direct_server_uses_documented_default_port():
    with patch("uvicorn.run") as run:
        main()
    run.assert_called_once_with(app, host="0.0.0.0", port=8000)
