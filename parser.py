import re
import os
import argparse
import sys

def parse_sql_and_generate_mermaid(sql_path):
    table_pattern = re.compile(r'CREATE TABLE "public"\."(\w+)"')
    # Match standard column definitions. 
    # Adjust regex if your SQL format varies slightly (e.g. no quotes, different casing).
    column_pattern = re.compile(r'^\s+"(\w+)"\s+([a-zA-Z0-9_\[\]]+).*')
    
    tables = {} # table_name -> list of (col_name, col_type)
    current_table = None
    
    try:
        with open(sql_path, 'r', encoding='utf-8') as f:
            for line in f:
                # Check for table start
                table_match = table_pattern.search(line)
                if table_match:
                    current_table = table_match.group(1)
                    tables[current_table] = []
                    continue
                
                # Check for table end
                if line.strip().startswith(')') and line.strip().endswith(';'):
                    current_table = None
                    continue
                
                # Check for column
                if current_table:
                    col_match = column_pattern.match(line)
                    if col_match:
                        col_name = col_match.group(1)
                        col_type = col_match.group(2)
                        tables[current_table].append((col_name, col_type))
    except FileNotFoundError:
        print(f"Error: File '{sql_path}' not found.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}", file=sys.stderr)
        sys.exit(1)

    # Generate Mermaid Content
    # Using init directive to increase max text size for large diagrams
    lines = ["%%{init: {'maxTextSize': 10000000}}%%", "erDiagram"]
    
    # 1. Add tables
    # Optimization: Filter columns to only include PK (id) and FKs (fk_...)
    # This significantly reduces the diagram size and complexity.
    for table, cols in tables.items():
        filtered_cols = [
            (col_name, col_type) 
            for col_name, col_type in cols 
            if col_name == 'id' or col_name.startswith('fk_')
        ]
        
        # Only add table if it has relevant columns (or you can choose to show all tables even if empty)
        lines.append(f'    {table} {{')
        for col_name, col_type in filtered_cols:
             lines.append(f'        {col_type} {col_name}')
        lines.append('    }')

    # 2. Infer relationships based on naming convention
    # Strategy: if column starts with fk_, try to match remainder to a table name.
    # Checks for both `{base}` and `bc_{base}` naming patterns.
    relationships = []
    table_set = set(tables.keys())
    
    for table, cols in tables.items():
        for col_name, _ in cols:
            if col_name.startswith('fk_'):
                # fk_factory_id -> factory
                # fk_process_id -> process
                
                base = col_name[3:] # remove fk_
                if base.endswith('_id'):
                    base = base[:-3]
                
                target = None
                
                # Try to find target table
                # Check explicit table name candidates
                candidates = [f"bc_{base}", base]
                
                for candidate in candidates:
                    if candidate in table_set:
                        target = candidate
                        break
                
                if target:
                    # Using non-identifying relationship: table }|..|| target
                    rel = f'    {table} }}|..|| {target} : "{col_name}"'
                    relationships.append(rel)
    
    lines.extend(relationships)
    
    return "\n".join(lines)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate Mermaid ER Diagram from PostgreSQL SQL file.")
    parser.add_argument("sql_file", help="Path to the .sql file")
    args = parser.parse_args()
    
    print(parse_sql_and_generate_mermaid(args.sql_file))
