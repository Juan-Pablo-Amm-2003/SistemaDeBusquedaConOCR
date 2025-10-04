import pytest
from unittest.mock import patch, MagicMock
from scripts.create_index import create_fulltext_index

def test_create_fulltext_index_success():
    """Test successful index creation."""
    db_config = {'server': 'localhost', 'database': 'test', 'user': 'user', 'password': 'pass'}

    with patch('scripts.create_index.pyodbc.connect') as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        result = create_fulltext_index(db_config)
        assert result is True
        mock_cursor.execute.assert_called()
        mock_conn.commit.assert_called()

def test_create_fulltext_index_failure():
    """Test index creation failure."""
    db_config = {'server': 'localhost', 'database': 'test', 'user': 'user', 'password': 'pass'}

    with patch('scripts.create_index.pyodbc.connect', side_effect=Exception("Connection failed")):
        result = create_fulltext_index(db_config)
        assert result is False

def test_index_query_content():
    """Test that the correct index query is executed."""
    db_config = {'server': 'localhost', 'database': 'test', 'user': 'user', 'password': 'pass'}

    with patch('scripts.create_index.pyodbc.connect') as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        create_fulltext_index(db_config)
        calls = [call[0][0] for call in mock_cursor.execute.call_args_list]
        assert any("CREATE FULLTEXT CATALOG" in call for call in calls)
        assert any("CREATE FULLTEXT INDEX" in call for call in calls)
