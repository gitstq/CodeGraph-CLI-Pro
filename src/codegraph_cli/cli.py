#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CLI Entry Point - Command-line interface for CodeGraph-CLI.
"""

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Optional, List

from .analyzer import CodeAnalyzer
from .visualizer import GraphVisualizer, Colors


def create_parser() -> argparse.ArgumentParser:
    """Create and configure argument parser."""
    parser = argparse.ArgumentParser(
        prog='codegraph',
        description='🔍 CodeGraph-CLI - Lightweight Code Knowledge Graph & Architecture Visualization Engine',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  codegraph ./my-project                      # Analyze a project
  codegraph . --format tree                   # Show tree view
  codegraph . --format stats                  # Show statistics only
  codegraph . --output report.json            # Export to JSON
  codegraph . --exclude venv tests            # Exclude directories
        """
    )

    parser.add_argument(
        'path',
        nargs='?',
        default='.',
        help='Path to analyze (default: current directory)'
    )

    parser.add_argument(
        '-f', '--format',
        choices=['tree', 'stats', 'graph', 'json', 'all'],
        default='all',
        help='Output format (default: all)'
    )

    parser.add_argument(
        '-o', '--output',
        type=str,
        help='Output file path for JSON export'
    )

    parser.add_argument(
        '--exclude',
        nargs='+',
        default=[],
        help='Additional patterns to exclude'
    )

    parser.add_argument(
        '--max-depth',
        type=int,
        default=5,
        help='Maximum tree depth (default: 5)'
    )

    parser.add_argument(
        '--no-color',
        action='store_true',
        help='Disable colored output'
    )

    parser.add_argument(
        '-v', '--version',
        action='version',
        version='%(prog)s 1.0.0'
    )

    parser.add_argument(
        '--top-files',
        type=int,
        default=10,
        help='Number of top files to show in metrics (default: 10)'
    )

    return parser


def print_banner(use_color: bool = True) -> None:
    """Print application banner."""
    if use_color:
        banner = f"""
{Colors.BRIGHT_CYAN}   ██████╗ ██████╗ ██████╗ ███████╗ ██████╗ ██████╗  █████╗ ██████╗ ██╗  ██╗{Colors.RESET}
{Colors.BRIGHT_CYAN}  ██╔════╝██╔═══██╗██╔══██╗██╔════╝██╔════╝ ██╔══██╗██╔══██╗██╔══██╗██║  ██║{Colors.RESET}
{Colors.BRIGHT_BLUE}  ██║     ██║   ██║██║  ██║█████╗  ██║  ███╗██████╔╝███████║██████╔╝███████║{Colors.RESET}
{Colors.BRIGHT_BLUE}  ██║     ██║   ██║██║  ██║██╔══╝  ██║   ██║██╔══██╗██╔══██║██╔═══╝ ██╔══██║{Colors.RESET}
{Colors.BRIGHT_MAGENTA}  ╚██████╗╚██████╔╝██████╔╝███████╗╚██████╔╝██║  ██║██║  ██║██║     ██║  ██║{Colors.RESET}
{Colors.BRIGHT_MAGENTA}   ╚═════╝ ╚═════╝ ╚═════╝ ╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝     ╚═╝  ╚═╝{Colors.RESET}
{Colors.BRIGHT_WHITE}  Lightweight Code Knowledge Graph & Architecture Visualization Engine v1.0.0{Colors.RESET}
{Colors.DIM}  Zero dependencies · Pure Python · TUI Dashboard · Multi-language support{Colors.RESET}
"""
    else:
        banner = """
   CodeGraph-CLI - Lightweight Code Knowledge Graph & Architecture Visualization Engine v1.0.0
   Zero dependencies · Pure Python · TUI Dashboard · Multi-language support
"""
    print(banner)


def main(args: Optional[List[str]] = None) -> int:
    """Main entry point."""
    parser = create_parser()
    parsed_args = parser.parse_args(args)

    use_color = not parsed_args.no_color and sys.stdout.isatty()
    visualizer = GraphVisualizer(use_colors=use_color)

    print_banner(use_color)

    # Validate path
    path = Path(parsed_args.path).resolve()
    if not path.exists():
        print(f"❌ Error: Path '{path}' does not exist.", file=sys.stderr)
        return 1

    print(f"🔍 Analyzing: {path}")
    print(f"⏳ This may take a moment...\n")

    # Run analysis
    try:
        exclude_patterns = [
            'venv', '.venv', 'env', '.env',
            '__pycache__', '.git', '.github',
            'node_modules', 'dist', 'build',
            '.pytest_cache', '.mypy_cache',
            '*.egg-info', '.tox'
        ] + parsed_args.exclude

        analyzer = CodeAnalyzer(str(path), exclude_patterns=exclude_patterns)
        data = analyzer.analyze_project()

        # Convert to serializable format
        serializable_data = {
            'nodes': [
                {
                    'id': n.id,
                    'name': n.name,
                    'node_type': n.node_type.value,
                    'file_path': n.file_path,
                    'line_start': n.line_start,
                    'line_end': n.line_end,
                    'docstring': n.docstring,
                    'decorators': n.decorators,
                    'parameters': n.parameters,
                    'return_type': n.return_type,
                    'parent_id': n.parent_id,
                    'complexity': n.complexity
                }
                for n in data['nodes']
            ],
            'edges': [
                {
                    'source': e.source,
                    'target': e.target,
                    'edge_type': e.edge_type,
                    'line_number': e.line_number
                }
                for e in data['edges']
            ],
            'metrics': [
                {
                    'file_path': m.file_path,
                    'lines_of_code': m.lines_of_code,
                    'comment_lines': m.comment_lines,
                    'blank_lines': m.blank_lines,
                    'cyclomatic_complexity': m.cyclomatic_complexity,
                    'function_count': m.function_count,
                    'class_count': m.class_count,
                    'import_count': m.import_count
                }
                for m in data['metrics']
            ],
            'summary': data['summary']
        }

        # Output based on format
        output_parts = []

        if parsed_args.format in ('all', 'stats'):
            output_parts.append(visualizer.render_summary_card(serializable_data))
            output_parts.append(visualizer.render_stats(serializable_data))

        if parsed_args.format in ('all', 'tree'):
            output_parts.append(visualizer.render_tree(serializable_data, max_depth=parsed_args.max_depth))

        if parsed_args.format in ('all', 'graph'):
            output_parts.append(visualizer.render_graph_ascii(serializable_data))

        if parsed_args.format in ('all', 'stats'):
            output_parts.append(visualizer.render_file_metrics(serializable_data, top_n=parsed_args.top_files))

        full_output = '\n'.join(output_parts)
        print(full_output)

        # Export to JSON if requested
        if parsed_args.output:
            output_path = Path(parsed_args.output)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(serializable_data, f, indent=2, ensure_ascii=False)
            print(f"\n💾 Exported to: {output_path}")

        print(f"\n✅ Analysis complete!")
        return 0

    except KeyboardInterrupt:
        print("\n\n⚠️  Analysis interrupted by user.")
        return 130
    except Exception as e:
        print(f"\n❌ Error during analysis: {e}", file=sys.stderr)
        if os.environ.get('DEBUG'):
            import traceback
            traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
