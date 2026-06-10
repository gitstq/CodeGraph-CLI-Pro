#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Terminal Visualizer Module - Renders code knowledge graph in terminal UI.
"""

import json
import math
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import asdict


class Colors:
    """ANSI color codes for terminal output."""
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    ITALIC = '\033[3m'
    UNDERLINE = '\033[4m'

    # Foreground colors
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'

    # Background colors
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'


class GraphVisualizer:
    """Visualizes code knowledge graph in terminal."""

    NODE_COLORS = {
        'module': Colors.BRIGHT_BLUE,
        'class': Colors.BRIGHT_GREEN,
        'function': Colors.BRIGHT_YELLOW,
        'method': Colors.BRIGHT_CYAN,
        'variable': Colors.BRIGHT_MAGENTA,
        'import': Colors.BRIGHT_BLACK,
    }

    EDGE_SYMBOLS = {
        'contains': '├──',
        'calls': '───►',
        'inherits': '───▲',
        'imports': '═══►',
        'references': '───●',
    }

    def __init__(self, use_colors: bool = True):
        self.use_colors = use_colors

    def _color(self, text: str, color: str) -> str:
        """Apply color to text if colors are enabled."""
        if self.use_colors:
            return f"{color}{text}{Colors.RESET}"
        return text

    def render_tree(self, data: Dict[str, Any], max_depth: int = 3) -> str:
        """Render code structure as a tree."""
        lines = []
        nodes = {n['id']: n for n in data.get('nodes', [])}
        edges = data.get('edges', [])

        # Build adjacency list
        children: Dict[str, List[str]] = {}
        edge_types: Dict[str, str] = {}
        for edge in edges:
            if edge['edge_type'] == 'contains':
                if edge['source'] not in children:
                    children[edge['source']] = []
                children[edge['source']].append(edge['target'])
                edge_types[edge['target']] = edge['edge_type']

        # Find root nodes (modules)
        roots = [n_id for n_id, n in nodes.items() if n['node_type'] == 'module']

        lines.append(self._color("📁 Code Structure Tree", Colors.BOLD + Colors.BRIGHT_WHITE))
        lines.append(self._color("=" * 60, Colors.DIM))

        for root in roots:
            self._render_tree_node(root, nodes, children, edge_types, lines, 0, max_depth, set())

        return '\n'.join(lines)

    def _render_tree_node(self, node_id: str, nodes: Dict[str, Any],
                          children: Dict[str, List[str]], edge_types: Dict[str, str],
                          lines: List[str], depth: int, max_depth: int,
                          visited: set, prefix: str = "") -> None:
        """Recursively render tree node."""
        if node_id in visited or depth > max_depth:
            return
        visited.add(node_id)

        node = nodes.get(node_id)
        if not node:
            return

        color = self.NODE_COLORS.get(node['node_type'], Colors.WHITE)
        icon = self._get_node_icon(node['node_type'])

        indent = "    " * depth
        connector = prefix if depth > 0 else ""

        name = node['name']
        if len(name) > 40:
            name = name[:37] + "..."

        line = f"{indent}{connector}{icon} {self._color(name, color)}"

        # Add metadata
        meta_parts = []
        if node.get('complexity', 0) > 10:
            meta_parts.append(self._color(f"⚠ complexity:{node['complexity']}", Colors.BRIGHT_RED))
        if node.get('parameters'):
            meta_parts.append(self._color(f"📎 {len(node['parameters'])} params", Colors.DIM))

        if meta_parts:
            line += "  " + " | ".join(meta_parts)

        lines.append(line)

        # Render children
        child_ids = children.get(node_id, [])
        for i, child_id in enumerate(child_ids):
            is_last = i == len(child_ids) - 1
            child_prefix = "└── " if is_last else "├── "
            self._render_tree_node(child_id, nodes, children, edge_types, lines,
                                   depth + 1, max_depth, visited.copy(), child_prefix)

    def _get_node_icon(self, node_type: str) -> str:
        """Get icon for node type."""
        icons = {
            'module': '📦',
            'class': '🔷',
            'function': '🔹',
            'method': '🔸',
            'variable': '📋',
            'import': '📥',
        }
        return icons.get(node_type, '•')

    def render_stats(self, data: Dict[str, Any]) -> str:
        """Render project statistics."""
        lines = []
        summary = data.get('summary', {})

        lines.append("")
        lines.append(self._color("📊 Project Statistics", Colors.BOLD + Colors.BRIGHT_WHITE))
        lines.append(self._color("=" * 60, Colors.DIM))

        # Basic stats
        stats = [
            ("📁 Total Files", summary.get('total_files', 0)),
            ("📝 Lines of Code", summary.get('total_lines_of_code', 0)),
            ("🔗 Total Nodes", summary.get('total_nodes', 0)),
            ("➡️  Total Edges", summary.get('total_edges', 0)),
            ("🌀 Cyclomatic Complexity", summary.get('total_cyclomatic_complexity', 0)),
        ]

        for label, value in stats:
            lines.append(f"  {label:<25} {self._color(str(value), Colors.BRIGHT_CYAN)}")

        # Node type distribution
        lines.append("")
        lines.append(self._color("📈 Node Type Distribution", Colors.BOLD))
        node_dist = summary.get('node_type_distribution', {})
        total_nodes = sum(node_dist.values())

        for node_type, count in sorted(node_dist.items(), key=lambda x: -x[1]):
            percentage = (count / total_nodes * 100) if total_nodes > 0 else 0
            bar_length = int(percentage / 2)
            bar = "█" * bar_length
            color = self.NODE_COLORS.get(node_type, Colors.WHITE)
            lines.append(f"  {self._color(node_type.upper(), color):<15} {count:>4} ({percentage:>5.1f}%) {self._color(bar, color)}")

        # Edge type distribution
        lines.append("")
        lines.append(self._color("🔗 Relationship Types", Colors.BOLD))
        edge_dist = summary.get('edge_type_distribution', {})
        for edge_type, count in sorted(edge_dist.items(), key=lambda x: -x[1]):
            symbol = self.EDGE_SYMBOLS.get(edge_type, '───')
            lines.append(f"  {symbol} {edge_type:<15} {count}")

        return '\n'.join(lines)

    def render_file_metrics(self, data: Dict[str, Any], top_n: int = 10) -> str:
        """Render file-level metrics."""
        lines = []
        metrics = data.get('metrics', [])

        if not metrics:
            return ""

        lines.append("")
        lines.append(self._color("📁 File Metrics (Top {} by Complexity)".format(top_n), Colors.BOLD + Colors.BRIGHT_WHITE))
        lines.append(self._color("=" * 80, Colors.DIM))

        # Sort by complexity (metrics are dicts now)
        sorted_metrics = sorted(metrics, key=lambda m: m.get('cyclomatic_complexity', 0), reverse=True)[:top_n]

        header = f"  {'File':<45} {'LOC':>8} {'Complexity':>12} {'Functions':>10} {'Classes':>8}"
        lines.append(self._color(header, Colors.BOLD))
        lines.append(self._color("  " + "-" * 85, Colors.DIM))

        for m in sorted_metrics:
            file_name = m.get('file_path', '')
            if len(file_name) > 42:
                file_name = "..." + file_name[-39:]

            complexity = m.get('cyclomatic_complexity', 0)
            complexity_color = Colors.BRIGHT_RED if complexity > 20 else \
                              Colors.BRIGHT_YELLOW if complexity > 10 else Colors.BRIGHT_GREEN

            line = f"  {file_name:<45} {m.get('lines_of_code', 0):>8} {self._color(str(complexity), complexity_color):>12} {m.get('function_count', 0):>10} {m.get('class_count', 0):>8}"
            lines.append(line)

        return '\n'.join(lines)

    def render_graph_ascii(self, data: Dict[str, Any], width: int = 80, height: int = 24) -> str:
        """Render a simple ASCII force-directed graph."""
        lines = []
        nodes = data.get('nodes', [])
        edges = data.get('edges', [])

        if len(nodes) > 50:
            lines.append(self._color("⚠️  Too many nodes for ASCII graph. Use tree view instead.", Colors.YELLOW))
            return '\n'.join(lines)

        # Simple layout: distribute nodes in a circle
        center_x, center_y = width // 2, height // 2
        radius = min(width, height) // 3

        positions = {}
        node_list = [n for n in nodes if n['node_type'] in ('module', 'class', 'function')]

        for i, node in enumerate(node_list):
            angle = 2 * math.pi * i / len(node_list) if node_list else 0
            x = int(center_x + radius * math.cos(angle))
            y = int(center_y + radius * math.sin(angle) * 0.5)
            positions[node['id']] = (max(0, min(width-1, x)), max(0, min(height-1, y)))

        # Create canvas
        canvas = [[' ' for _ in range(width)] for _ in range(height)]

        # Draw edges
        for edge in edges:
            if edge['source'] in positions and edge['target'] in positions:
                x1, y1 = positions[edge['source']]
                x2, y2 = positions[edge['target']]
                self._draw_line(canvas, x1, y1, x2, y2, '.')

        # Draw nodes
        for node in node_list:
            if node['id'] in positions:
                x, y = positions[node['id']]
                symbol = self._get_node_symbol(node['node_type'])
                if 0 <= y < height and 0 <= x < width:
                    canvas[y][x] = symbol

        lines.append("")
        lines.append(self._color("🕸️  Code Relationship Graph (ASCII)", Colors.BOLD + Colors.BRIGHT_WHITE))
        lines.append(self._color("=" * width, Colors.DIM))

        for row in canvas:
            lines.append(''.join(row))

        # Legend
        lines.append("")
        legend = "📦 Module  🔷 Class  🔹 Function  ... Calls"
        lines.append(self._color(legend, Colors.DIM))

        return '\n'.join(lines)

    def _draw_line(self, canvas: List[List[str]], x1: int, y1: int, x2: int, y2: int, char: str) -> None:
        """Draw a line on the canvas using Bresenham's algorithm."""
        dx = abs(x2 - x1)
        dy = abs(y2 - y1)
        x, y = x1, y1
        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1

        if dx > dy:
            err = dx // 2
            while x != x2:
                if 0 <= y < len(canvas) and 0 <= x < len(canvas[0]):
                    if canvas[y][x] == ' ':
                        canvas[y][x] = char
                err -= dy
                if err < 0:
                    y += sy
                    err += dx
                x += sx
        else:
            err = dy // 2
            while y != y2:
                if 0 <= y < len(canvas) and 0 <= x < len(canvas[0]):
                    if canvas[y][x] == ' ':
                        canvas[y][x] = char
                err -= dx
                if err < 0:
                    x += sx
                    err += dy
                y += sy

    def _get_node_symbol(self, node_type: str) -> str:
        """Get single character symbol for node type."""
        symbols = {
            'module': 'M',
            'class': 'C',
            'function': 'F',
            'method': 'm',
        }
        return symbols.get(node_type, '?')

    def render_json(self, data: Dict[str, Any]) -> str:
        """Render data as formatted JSON."""
        return json.dumps(data, indent=2, default=str, ensure_ascii=False)

    def render_summary_card(self, data: Dict[str, Any]) -> str:
        """Render a compact summary card."""
        lines = []
        summary = data.get('summary', {})

        lines.append("")
        lines.append(self._color("╔" + "═" * 58 + "╗", Colors.BRIGHT_BLUE))
        lines.append(self._color("║" + " CodeGraph-CLI Analysis Summary".center(58) + "║", Colors.BRIGHT_BLUE))
        lines.append(self._color("╠" + "═" * 58 + "╣", Colors.BRIGHT_BLUE))

        stats = [
            ("Files Analyzed", summary.get('total_files', 0)),
            ("Lines of Code", summary.get('total_lines_of_code', 0)),
            ("Code Entities", summary.get('total_nodes', 0)),
            ("Relationships", summary.get('total_edges', 0)),
            ("Complexity Score", summary.get('total_cyclomatic_complexity', 0)),
        ]

        for label, value in stats:
            line = f"  {label:<20} {str(value):>30}  "
            lines.append(self._color("║" + line + "║", Colors.BRIGHT_WHITE))

        lines.append(self._color("╚" + "═" * 58 + "╝", Colors.BRIGHT_BLUE))

        return '\n'.join(lines)
