import pytest
from unittest.mock import patch, MagicMock
from src.db import get_conn, search_by_name, get_by_codigo, get_by_troquel, search_sp, search_fuzzy

def test_get_conn():
    with patch('src.db.pyodbc.connect') as mock_connect:
        mock_conn = MagicMock()
        mock_connect.return_value = mock_conn
        conn = get_conn()
        mock_connect.assert_called_once()
        assert conn == mock_conn

def test_search_by_name():
    with patch('src.db.pyodbc.connect') as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_results = [('123', 'troquel1', 'Amoxicilina 500', 10.5)]
        mock_cursor.fetchall.return_value = mock_results
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        result = search_by_name('amoxi', 10)
        assert result == mock_results

def test_get_by_codigo():
    with patch('src.db.pyodbc.connect') as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_result = ('123', 'troquel1', 'Amoxicilina 500', 10.5)
        mock_cursor.fetchone.return_value = mock_result
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        result = get_by_codigo('123')
        assert result == mock_result

def test_get_by_troquel():
    with patch('src.db.pyodbc.connect') as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_result = ('123', 'troquel1', 'Amoxicilina 500', 10.5)
        mock_cursor.fetchone.return_value = mock_result
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        result = get_by_troquel('troquel1')
        assert result == mock_result

def test_search_sp():
    with patch('src.db.pyodbc.connect') as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_results = [('123', 'troquel1', 'Amoxicilina 500', 10.5)]
        mock_cursor.fetchall.return_value = mock_results
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        result = search_sp('amoxi', 10)
        assert result == mock_results

def test_search_fuzzy():
    mock_base = [('123', 'troquel1', 'Amoxicilina 500', 10.5), ('456', 'troquel2', 'Ibuprofeno 200', 8.0)]
    with patch('src.db.search_by_name', return_value=mock_base):
        result = search_fuzzy('amoxi', 1)
        assert len(result) == 1
        assert result[0][0] == '123'