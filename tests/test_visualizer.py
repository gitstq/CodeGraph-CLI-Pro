#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unit tests for the visualizer module."""

from codegraph_cli.visualizer import GraphVisualizer, Colors


class TestGraphVisualizer:
    """Test cases for GraphVisualizer."""

    def test_init(self):
        """Test visualizer initialization."""
        viz = GraphVisualizer(use_colors=True)
        assert viz.use_colors is True

        viz_no_color = GraphVisualizer(use_colors=False)
        assert viz_no_color.use_colors is False

    def test_color(self):
        """Test color application."""
        viz = GraphVisualizer(use_colors=True)
        text = viz._color("test", Colors.RED)
        assert Colors.RED in text
        assert Colors.RESET in text

        viz_no_color = GraphVisualizer(use_colors=False)
        text_no_color = viz_no_color._color("test", Colors.RED)
        assert text_no_color == "test"

    def test_render_tree(self):
        """Test tree rendering."""
        viz = GraphVisualizer(use_colors=False)
        data = {
            'nodes': [
                {'id': 'mod1', 'name': 'module1', 'node_type': 'module', 'line_start': 1, 'line_end': 10},
                {'id': 'cls1', 'name': 'Class1', 'node_type': 'class', 'line_start': 2, 'line_end': 8, 'parent_id': 'mod1'},
                {'id': 'func1', 'name': 'func1', 'node_type': 'function', 'line_start': 3, 'line_end': 5, 'parent_id': 'cls1'},
            ],
            'edges': [
                {'source': 'mod1', 'target': 'cls1', 'edge_type': 'contains'},
                {'source': 'cls1', 'target': 'func1', 'edge_type': 'contains'},
            ]
        }
        output = viz.render_tree(data, max_depth=3)
        assert 'module1' in output
        assert 'Class1' in output
        assert 'func1' in output

    def test_render_stats(self):
        """Test stats rendering."""
        viz = GraphVisualizer(use_colors=False)
        data = {
            'summary': {
                'total_files': 5,
                'total_lines_of_code': 1000,
                'total_nodes': 50,
                'total_edges': 100,
                'total_cyclomatic_complexity': 75,
                'node_type_distribution': {
                    'module': 5,
                    'class': 10,
                    'function': 35
                },
                'edge_type_distribution': {
                    'contains': 50,
                    'calls': 30,
                    'imports': 20
                }
            }
        }
        output = viz.render_stats(data)
        assert '5' in output
        assert '1000' in output
        assert 'module' in output.lower()
        assert 'class' in output.lower()

    def test_render_summary_card(self):
        """Test summary card rendering."""
        viz = GraphVisualizer(use_colors=False)
        data = {
            'summary': {
                'total_files': 10,
                'total_lines_of_code': 5000,
                'total_nodes': 100,
                'total_edges': 200,
                'total_cyclomatic_complexity': 150
            }
        }
        output = viz.render_summary_card(data)
        assert '10' in output
        assert '5000' in output
        assert 'Analysis Summary' in output

    def test_render_json(self):
        """Test JSON rendering."""
        viz = GraphVisualizer(use_colors=False)
        data = {'key': 'value', 'number': 42}
        output = viz.render_json(data)
        assert '"key"' in output
        assert '"value"' in output
        assert '42' in output

    def test_get_node_icon(self):
        """Test node icon selection."""
        viz = GraphVisualizer(use_colors=False)
        assert viz._get_node_icon('module') == '📦'
        assert viz._get_node_icon('class') == '🔷'
        assert viz._get_node_icon('function') == '🔹'
        assert viz._get_node_icon('unknown') == '•'
