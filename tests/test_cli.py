#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unit tests for the CLI module."""

import tempfile
from pathlib import Path

from codegraph_cli.cli import create_parser, main


class TestCLI:
    """Test cases for CLI."""

    def test_parser_creation(self):
        """Test argument parser creation."""
        parser = create_parser()
        assert parser is not None

    def test_parser_default_args(self):
        """Test parser default arguments."""
        parser = create_parser()
        args = parser.parse_args([])
        assert args.path == '.'
        assert args.format == 'all'
        assert args.max_depth == 5
        assert args.no_color is False

    def test_parser_custom_args(self):
        """Test parser with custom arguments."""
        parser = create_parser()
        args = parser.parse_args(['/tmp', '--format', 'tree', '--max-depth', '3', '--no-color'])
        assert args.path == '/tmp'
        assert args.format == 'tree'
        assert args.max_depth == 3
        assert args.no_color is True

    def test_main_with_valid_path(self):
        """Test main function with valid path."""
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "test.py").write_text('''
def hello():
    return "world"
''')
            result = main([str(root), '--format', 'stats', '--no-color'])
            assert result == 0

    def test_main_with_invalid_path(self):
        """Test main function with invalid path."""
        result = main(['/nonexistent/path', '--no-color'])
        assert result == 1

    def test_main_json_output(self):
        """Test main function with JSON output."""
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "test.py").write_text('''
def hello():
    return "world"
''')
            output_file = root / "output.json"
            result = main([str(root), '--format', 'json', '--output', str(output_file), '--no-color'])
            assert result == 0
            assert output_file.exists()
            content = output_file.read_text()
            assert 'nodes' in content
            assert 'edges' in content
