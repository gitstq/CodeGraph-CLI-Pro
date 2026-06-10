#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Code Analyzer Module - Parses source code and extracts structural information.
"""

import ast
import os
import re
from pathlib import Path
from typing import Dict, List, Set, Tuple, Optional, Any
from dataclasses import dataclass, field
from enum import Enum


class NodeType(Enum):
    MODULE = "module"
    CLASS = "class"
    FUNCTION = "function"
    METHOD = "method"
    VARIABLE = "variable"
    IMPORT = "import"


@dataclass
class CodeNode:
    """Represents a node in the code knowledge graph."""
    id: str
    name: str
    node_type: NodeType
    file_path: str
    line_start: int
    line_end: int
    docstring: Optional[str] = None
    decorators: List[str] = field(default_factory=list)
    parameters: List[str] = field(default_factory=list)
    return_type: Optional[str] = None
    parent_id: Optional[str] = None
    complexity: int = 0


@dataclass
class CodeEdge:
    """Represents a relationship between code nodes."""
    source: str
    target: str
    edge_type: str  # calls, inherits, imports, contains, references
    line_number: Optional[int] = None


@dataclass
class FileMetrics:
    """Metrics for a single file."""
    file_path: str
    lines_of_code: int
    comment_lines: int
    blank_lines: int
    cyclomatic_complexity: int
    function_count: int
    class_count: int
    import_count: int


class CodeAnalyzer:
    """Analyzes Python source code and extracts structural information."""

    SUPPORTED_EXTENSIONS = {'.py', '.js', '.ts', '.java', '.go', '.rs', '.cpp', '.c', '.h'}

    def __init__(self, root_path: str, exclude_patterns: Optional[List[str]] = None):
        self.root_path = Path(root_path).resolve()
        self.exclude_patterns = exclude_patterns or [
            'venv', '.venv', 'env', '.env',
            '__pycache__', '.git', '.github',
            'node_modules', 'dist', 'build',
            '.pytest_cache', '.mypy_cache',
            '*.egg-info', '.tox'
        ]
        self.nodes: Dict[str, CodeNode] = {}
        self.edges: List[CodeEdge] = []
        self.file_metrics: List[FileMetrics] = []
        self.module_imports: Dict[str, Set[str]] = {}

    def _should_exclude(self, path: Path) -> bool:
        """Check if a path should be excluded from analysis."""
        path_str = str(path)
        for pattern in self.exclude_patterns:
            if pattern in path_str:
                return True
        return False

    def _get_file_language(self, file_path: Path) -> str:
        """Determine the programming language of a file."""
        extension_map = {
            '.py': 'python',
            '.js': 'javascript',
            '.ts': 'typescript',
            '.java': 'java',
            '.go': 'go',
            '.rs': 'rust',
            '.cpp': 'cpp',
            '.c': 'c',
            '.h': 'c',
        }
        return extension_map.get(file_path.suffix, 'unknown')

    def discover_files(self) -> List[Path]:
        """Discover all source files in the project."""
        files = []
        if self.root_path.is_file():
            if self.root_path.suffix in self.SUPPORTED_EXTENSIONS:
                return [self.root_path]
            return []

        for path in self.root_path.rglob('*'):
            if path.is_file() and path.suffix in self.SUPPORTED_EXTENSIONS:
                if not self._should_exclude(path):
                    files.append(path)
        return sorted(files)

    def analyze_file(self, file_path: Path) -> Tuple[List[CodeNode], List[CodeEdge], FileMetrics]:
        """Analyze a single source file."""
        language = self._get_file_language(file_path)

        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
        except Exception:
            return [], [], FileMetrics(str(file_path), 0, 0, 0, 0, 0, 0, 0)

        if language == 'python':
            return self._analyze_python_file(file_path, content)
        else:
            return self._analyze_generic_file(file_path, content, language)

    def _analyze_python_file(self, file_path: Path, content: str) -> Tuple[List[CodeNode], List[CodeEdge], FileMetrics]:
        """Analyze a Python file using AST."""
        nodes = []
        edges = []
        lines = content.split('\n')

        # Calculate basic metrics
        loc = len(lines)
        comment_lines = sum(1 for line in lines if line.strip().startswith('#'))
        blank_lines = sum(1 for line in lines if not line.strip())

        try:
            tree = ast.parse(content)
        except SyntaxError:
            return nodes, edges, FileMetrics(str(file_path), loc, comment_lines, blank_lines, 0, 0, 0, 0)

        module_id = f"{file_path}::module"
        module_node = CodeNode(
            id=module_id,
            name=file_path.stem,
            node_type=NodeType.MODULE,
            file_path=str(file_path),
            line_start=1,
            line_end=loc,
            docstring=ast.get_docstring(tree)
        )
        nodes.append(module_node)

        complexity = 0
        function_count = 0
        class_count = 0
        import_count = 0

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                import_count += 1
                for alias in node.names:
                    edges.append(CodeEdge(
                        source=module_id,
                        target=f"import::{alias.name}",
                        edge_type="imports",
                        line_number=node.lineno
                    ))
            elif isinstance(node, ast.ImportFrom):
                import_count += 1
                module = node.module or ''
                for alias in node.names:
                    edges.append(CodeEdge(
                        source=module_id,
                        target=f"import::{module}.{alias.name}",
                        edge_type="imports",
                        line_number=node.lineno
                    ))
            elif isinstance(node, ast.ClassDef):
                class_count += 1
                class_id = f"{file_path}::class::{node.name}"
                decorators = [self._get_name(d) for d in node.decorator_list]

                class_node = CodeNode(
                    id=class_id,
                    name=node.name,
                    node_type=NodeType.CLASS,
                    file_path=str(file_path),
                    line_start=node.lineno,
                    line_end=node.end_lineno or node.lineno,
                    docstring=ast.get_docstring(node),
                    decorators=decorators,
                    parent_id=module_id
                )
                nodes.append(class_node)
                edges.append(CodeEdge(
                    source=module_id,
                    target=class_id,
                    edge_type="contains"
                ))

                # Handle inheritance
                for base in node.bases:
                    base_name = self._get_name(base)
                    edges.append(CodeEdge(
                        source=class_id,
                        target=f"inherit::{base_name}",
                        edge_type="inherits",
                        line_number=node.lineno
                    ))

            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                function_count += 1
                func_type = NodeType.METHOD if self._is_method(node, tree) else NodeType.FUNCTION
                parent = self._find_parent_class(node, tree)
                parent_id = f"{file_path}::class::{parent}" if parent else module_id
                func_id = f"{parent_id}::function::{node.name}" if parent else f"{file_path}::function::{node.name}"

                decorators = [self._get_name(d) for d in node.decorator_list]
                params = [arg.arg for arg in node.args.args + node.args.kwonlyargs]
                if node.args.vararg:
                    params.append(f"*{node.args.vararg.arg}")
                if node.args.kwarg:
                    params.append(f"**{node.args.kwarg.arg}")

                # Calculate cyclomatic complexity
                func_complexity = self._calculate_complexity(node)
                complexity += func_complexity

                func_node = CodeNode(
                    id=func_id,
                    name=node.name,
                    node_type=func_type,
                    file_path=str(file_path),
                    line_start=node.lineno,
                    line_end=node.end_lineno or node.lineno,
                    docstring=ast.get_docstring(node),
                    decorators=decorators,
                    parameters=params,
                    return_type=self._get_annotation(node.returns),
                    parent_id=parent_id,
                    complexity=func_complexity
                )
                nodes.append(func_node)
                edges.append(CodeEdge(
                    source=parent_id,
                    target=func_id,
                    edge_type="contains"
                ))

        # Analyze function calls
        self._analyze_calls(tree, file_path, nodes, edges)

        metrics = FileMetrics(
            file_path=str(file_path),
            lines_of_code=loc,
            comment_lines=comment_lines,
            blank_lines=blank_lines,
            cyclomatic_complexity=complexity,
            function_count=function_count,
            class_count=class_count,
            import_count=import_count
        )

        return nodes, edges, metrics

    def _analyze_generic_file(self, file_path: Path, content: str, language: str) -> Tuple[List[CodeNode], List[CodeEdge], FileMetrics]:
        """Generic analysis for non-Python files using regex patterns."""
        nodes = []
        edges = []
        lines = content.split('\n')
        loc = len(lines)
        comment_lines = 0
        blank_lines = sum(1 for line in lines if not line.strip())

        # Simple comment detection
        comment_patterns = {
            'javascript': r'^\s*//',
            'typescript': r'^\s*//',
            'java': r'^\s*//',
            'go': r'^\s*//',
            'rust': r'^\s*//',
            'cpp': r'^\s*//',
            'c': r'^\s*//',
        }

        pattern = comment_patterns.get(language, r'^\s*#')
        comment_lines = sum(1 for line in lines if re.match(pattern, line.strip()))

        # Extract function/class definitions with regex
        func_pattern = re.compile(r'(?:function\s+([a-zA-Z_][a-zA-Z0-9_]*)|(?:public|private|protected|static|\s)*\s*(?:async\s+)?(?:function\s+)?([a-zA-Z_][a-zA-Z0-9_]*)\s*\()')
        class_pattern = re.compile(r'(?:class|interface|struct)\s+([a-zA-Z_][a-zA-Z0-9_]*)')

        module_id = f"{file_path}::module"
        nodes.append(CodeNode(
            id=module_id,
            name=file_path.stem,
            node_type=NodeType.MODULE,
            file_path=str(file_path),
            line_start=1,
            line_end=loc
        ))

        func_count = 0
        class_count = 0

        for i, line in enumerate(lines, 1):
            class_match = class_pattern.search(line)
            if class_match:
                class_count += 1
                name = class_match.group(1)
                class_id = f"{file_path}::class::{name}"
                nodes.append(CodeNode(
                    id=class_id,
                    name=name,
                    node_type=NodeType.CLASS,
                    file_path=str(file_path),
                    line_start=i,
                    line_end=i
                ))
                edges.append(CodeEdge(source=module_id, target=class_id, edge_type="contains"))

            func_match = func_pattern.search(line)
            if func_match:
                func_count += 1
                name = func_match.group(1) or func_match.group(2)
                if name:
                    func_id = f"{file_path}::function::{name}"
                    nodes.append(CodeNode(
                        id=func_id,
                        name=name,
                        node_type=NodeType.FUNCTION,
                        file_path=str(file_path),
                        line_start=i,
                        line_end=i
                    ))
                    edges.append(CodeEdge(source=module_id, target=func_id, edge_type="contains"))

        metrics = FileMetrics(
            file_path=str(file_path),
            lines_of_code=loc,
            comment_lines=comment_lines,
            blank_lines=blank_lines,
            cyclomatic_complexity=0,
            function_count=func_count,
            class_count=class_count,
            import_count=0
        )

        return nodes, edges, metrics

    def _get_name(self, node: ast.AST) -> str:
        """Extract name from AST node."""
        if isinstance(node, ast.Name):
            return node.id
        elif isinstance(node, ast.Attribute):
            return f"{self._get_name(node.value)}.{node.attr}"
        elif isinstance(node, ast.Constant):
            return str(node.value)
        return ""

    def _get_annotation(self, node: Optional[ast.AST]) -> Optional[str]:
        """Extract type annotation."""
        if node is None:
            return None
        return self._get_name(node)

    def _is_method(self, node: ast.FunctionDef, tree: ast.Module) -> bool:
        """Check if a function is a method."""
        for parent in ast.walk(tree):
            if isinstance(parent, ast.ClassDef):
                for child in ast.iter_child_nodes(parent):
                    if child is node:
                        return True
        return False

    def _find_parent_class(self, node: ast.FunctionDef, tree: ast.Module) -> Optional[str]:
        """Find the parent class name of a method."""
        for parent in ast.walk(tree):
            if isinstance(parent, ast.ClassDef):
                for child in ast.iter_child_nodes(parent):
                    if child is node:
                        return parent.name
        return None

    def _calculate_complexity(self, node: ast.FunctionDef) -> int:
        """Calculate cyclomatic complexity of a function."""
        complexity = 1
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.While, ast.For, ast.ExceptHandler,
                                ast.With, ast.Assert, ast.comprehension)):
                complexity += 1
            elif isinstance(child, ast.BoolOp):
                complexity += len(child.values) - 1
        return complexity

    def _analyze_calls(self, tree: ast.Module, file_path: Path, nodes: List[CodeNode], edges: List[CodeEdge]) -> None:
        """Analyze function calls within the AST."""
        func_map = {n.name: n.id for n in nodes if n.node_type in (NodeType.FUNCTION, NodeType.METHOD)}

        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                caller = self._find_enclosing_function(node, tree, file_path)
                if caller:
                    callee_name = self._get_name(node.func)
                    if callee_name in func_map:
                        edges.append(CodeEdge(
                            source=caller,
                            target=func_map[callee_name],
                            edge_type="calls",
                            line_number=node.lineno
                        ))

    def _find_enclosing_function(self, node: ast.AST, tree: ast.Module, file_path: Path) -> Optional[str]:
        """Find the enclosing function for a call node."""
        for func_node in ast.walk(tree):
            if isinstance(func_node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                for child in ast.walk(func_node):
                    if child is node:
                        parent = self._find_parent_class(func_node, tree)
                        if parent:
                            return f"{file_path}::class::{parent}::function::{func_node.name}"
                        return f"{file_path}::function::{func_node.name}"
        return None

    def analyze_project(self) -> Dict[str, Any]:
        """Analyze the entire project and return complete graph data."""
        files = self.discover_files()

        for file_path in files:
            nodes, edges, metrics = self.analyze_file(file_path)
            for node in nodes:
                self.nodes[node.id] = node
            self.edges.extend(edges)
            self.file_metrics.append(metrics)

        return {
            'nodes': list(self.nodes.values()),
            'edges': self.edges,
            'metrics': self.file_metrics,
            'summary': self._generate_summary()
        }

    def _generate_summary(self) -> Dict[str, Any]:
        """Generate project summary statistics."""
        total_loc = sum(m.lines_of_code for m in self.file_metrics)
        total_complexity = sum(m.cyclomatic_complexity for m in self.file_metrics)
        total_files = len(self.file_metrics)

        node_types = {}
        for node in self.nodes.values():
            node_types[node.node_type.value] = node_types.get(node.node_type.value, 0) + 1

        edge_types = {}
        for edge in self.edges:
            edge_types[edge.edge_type] = edge_types.get(edge.edge_type, 0) + 1

        return {
            'total_files': total_files,
            'total_lines_of_code': total_loc,
            'total_cyclomatic_complexity': total_complexity,
            'total_nodes': len(self.nodes),
            'total_edges': len(self.edges),
            'node_type_distribution': node_types,
            'edge_type_distribution': edge_types,
            'average_complexity_per_file': total_complexity / total_files if total_files > 0 else 0
        }
