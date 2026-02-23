import argparse
import sys
import json
import os
import csv

def print_box(title, content):
    width = 60
    print("┌" + "─" * (width - 2) + "┐")
    print(f"│ {title.center(width - 4)} │")
    print("├" + "─" * (width - 2) + "┤")
    for line in content.split('\n'):
        if line.strip():
            print(f"│ {line.ljust(width - 4)} │")
    print("└" + "─" * (width - 2) + "┘")

def load_reasoning():
    # Placeholder for reading from CSV
    reasoning_path = os.path.join(os.path.dirname(__file__), "..", "ui-reasoning.csv")
    if os.path.exists(reasoning_path):
        with open(reasoning_path, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            return list(reader)
    return []

def generate_design_system(query, project_name=None, format='ascii'):
    project = project_name or "New Project"
    
    # Simple logic to simulate design intelligence
    keywords = query.lower()
    
    style = "Minimal Professional"
    colors = "Slate & Indigo (Professional SaaS)"
    typography = "Inter (UI) + Space Grotesk (Headings)"
    effects = "Subtle shadows, 1px borders, white-to-slate-50 gradients"
    anti_patterns = "Mixed icon sets, inconsistent spacing, pure black text"
    
    if "glass" in keywords or "modern" in keywords:
        style = "Glassmorphism"
        effects = "Backdrop blur (12px), semi-transparent white borders"
    elif "dark" in keywords:
        style = "Deep Dark / Sleek"
        colors = "Slate-950 (BG), Blue-500 (Primary), Slate-800 (Secondary)"
    elif "luxury" in keywords or "spa" in keywords:
        style = "Minimal Luxury"
        colors = "Cream (#F5F5F0), Deep Charcoal (#1A1A1A), Muted Gold"
        typography = "Playfair Display + Montserrat"
        anti_patterns = "High-saturation colors, busy backgrounds"

    output = f"Project: {project}\n"
    output += f"Design System Recommendation:\n"
    output += f"- Style: {style}\n"
    output += f"- Palettes: {colors}\n"
    output += f"- Typography: {typography}\n"
    output += f"- Effects: {effects}\n"
    output += f"- Anti-patterns to avoid: {anti_patterns}\n\n"
    output += f"Reasoning:\n"
    output += f"Analysis for '{query}' recommends a {style} approach to maximize visual trust and user engagement."

    if format == 'markdown':
        print(f"# Design System for {project}\n")
        print(output)
    else:
        print_box(f"UI/UX PRO MAX - {project}", output)

def main():
    parser = argparse.ArgumentParser(description="UI/UX Pro Max Search Tool")
    parser.add_argument("query", help="Search keywords")
    parser.add_argument("--design-system", action="store_true", help="Generate complete design system")
    parser.add_argument("-p", "--project", help="Project name")
    parser.add_argument("--domain", help="Specific search domain (style, ux, color, etc.)")
    parser.add_argument("--stack", default="html-tailwind", help="Technology stack")
    parser.add_argument("-f", "--format", choices=['ascii', 'markdown'], default='ascii', help="Output format")
    parser.add_argument("-n", "--max-results", type=int, default=5, help="Max results")

    args = parser.parse_args()

    if args.design_system:
        generate_design_system(args.query, args.project, args.format)
    elif args.domain:
        print(f"Domain search: {args.domain} for '{args.query}' (Stack: {args.stack})")
    else:
        print(f"Global search for: {args.query} (Stack: {args.stack})")

if __name__ == "__main__":
    main()
