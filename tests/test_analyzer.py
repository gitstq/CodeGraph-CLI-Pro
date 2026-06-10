#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unit tests for the analyzer module."""

import ast
import tempfile
from pathlib import Path

from codegraph_cli.analyzer import (
    CodeAnalyzer, CodeNode, NodeType, FileMetrics
)


class TestCodeAnalyzer:
    """Test cases for CodeAnalyzer."""

    def test_init(self):
        """Test analyzer initialization."""
        analyzer = CodeAnalyzer("/tmp")
        assert analyzer.root_path == Path("/tmp").resolve()
        assert len(analyzer.exclude_patterns) > 0

    def test_should_exclude(self):
        """Test exclusion logic."""
        analyzer = CodeAnalyzer("/tmp")
        assert analyzer._should_exclude(Path("/tmp/venv/file.py"))
        assert analyzer._should_exclude(Path("/tmp/.git/config"))
        assert not analyzer._should_exclude(Path("/tmp/src/main.py"))

    def test_get_file_language(self):
        """Test language detection."""
        analyzer = CodeAnalyzer("/tmp")
        assert analyzer._get_file_language(Path("test.py")) == "python"
        assert analyzer._get_file_language(Path("test.js")) == "javascript"
        assert analyzer._get_file_language(Path("test.ts")) == "typescript"
        assert analyzer._get_file_language(Path("test.unknown")) == "unknown"

    def test_analyze_python_file(self):
        """Test Python file analysis."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write('''
"""Test module."""
import os
from pathlib import Path

class MyClass:
    """A test class."""

    def __init__(self, name: str):
        self.name = name

    def greet(self) -> str:
        return f"Hello, {self.name}"

def standalone_func(x: int) -> int:
    """A standalone function."""
    if x > 0:
        return x * 2
    return 0
''')
            temp_path = Path(f.name)

        try:
            analyzer = CodeAnalyzer(str(temp_path.parent))
            nodes, edges, metrics = analyzer.analyze_file(temp_path)

            assert len(nodes) > 0
            assert any(n.node_type == NodeType.MODULE for n in nodes)
            assert any(n.node_type == NodeType.CLASS for n in nodes)
            assert any(n.node_type == NodeType.FUNCTION for n in nodes)
            assert any(n.node_type == NodeType.METHOD for n in nodes)
            assert metrics.lines_of_code > 0
        finally:
            temp_path.unlink()

    def test_analyze_generic_file(self):
        """Test generic file analysis."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False) as f:
            f.write('''
// Test JavaScript file
function hello(name) {
    return "Hello, " + name;
}

class MyClass {
    constructor() {
        this.value = 42;
    }
}
''')
            temp_path = Path(f.name)

        try:
            analyzer = CodeAnalyzer(str(temp_path.parent))
            nodes, edges, metrics = analyzer.analyze_file(temp_path)

            assert len(nodes) > 0
            assert metrics.lines_of_code > 0
        finally:
            temp_path.unlink()

    def test_calculate_complexity(self):
        """Test cyclomatic complexity calculation."""
        analyzer = CodeAnalyzer("/tmp")

        code = '''
def simple():
    return 1

def complex_func(x):
    if x > 0:
        if x < 10:
            return x
        elif x < 20:
            return x * 2
        else:
            return x * 3
    return 0
'''
        tree = ast.parse(code)
        funcs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]

        simple_complexity = analyzer._calculate_complexity(funcs[0])
        complex_complexity = analyzer._calculate_complexity(funcs[1])

        assert simple_complexity == 1
        assert complex_complexity > 1

    def test_discover_files(self):
        """Test file discovery."""
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "src").mkdir()
            (root / "src" / "main.py").write_text("print('hello')")
            (root / "src" / "utils.py").write_text("def helper(): pass")
            (root / "venv").mkdir()
            (root / "venv" / "lib.py").write_text("# ignore")

            analyzer = CodeAnalyzer(str(root))
            files = analyzer.discover_files()

            assert len(files) == 2
            assert all(f.name.endswith('.py') for f in files)
            assert not any('venv' in str(f) for f in files)

    def test_generate_summary(self):
        """Test summary generation."""
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "test.py").write_text('''
def func1():
    pass

def func2():
    if True:
        return 1
    return 0

class MyClass:
    def method(self):
        pass
''')
            analyzer = CodeAnalyzer(str(root))
            data = analyzer.analyze_project()
            summary = data['summary']

            assert summary['total_files'] == 1
            assert summary['total_nodes'] > 0
            assert summary['total_edges'] > 0
            assert 'node_type_distribution' in summary
            assert 'edge_type_distribution' in summary
