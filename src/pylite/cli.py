"""
Command-line interface for PyLite transpiler
"""
import argparse
import sys
import os
from .transpiler import Transpiler, TranspileError


def main():
    parser = argparse.ArgumentParser(
        prog='pylite',
        description='PyLite - A simplified programming language that transpiles to Python',
        epilog='Example: pylite input.pl -o output.py'
    )
    
    parser.add_argument(
        'input',
        nargs='?',
        help='Input PyLite source file (.pl or .pylite)'
    )
    
    parser.add_argument(
        '-o', '--output',
        help='Output Python file (default: prints to stdout)'
    )
    
    parser.add_argument(
        '-d', '--debug',
        action='store_true',
        help='Enable debug mode (show tokens and AST)'
    )
    
    parser.add_argument(
        '-r', '--run',
        action='store_true',
        help='Run the transpiled Python code after compilation'
    )
    
    parser.add_argument(
        '-v', '--version',
        action='version',
        version='%(prog)s 1.0.0'
    )
    
    parser.add_argument(
        '-c', '--code',
        help='Transpile code string directly instead of file'
    )
    
    parser.add_argument(
        '--repl',
        action='store_true',
        help='Start interactive REPL mode'
    )
    
    args = parser.parse_args()
    
    if args.repl:
        run_repl(args.debug)
        return
    
    if args.code:
        transpile_code(args.code, args.output, args.debug, args.run)
        return
    
    if not args.input:
        parser.print_help()
        sys.exit(1)
    
    transpile_file(args.input, args.output, args.debug, args.run)


def transpile_code(code: str, output: str, debug: bool, run: bool):
    try:
        transpiler = Transpiler(debug=debug)
        python_code = transpiler.transpile(code)
        
        if output:
            with open(output, 'w', encoding='utf-8') as f:
                f.write(python_code)
            print(f"Transpiled to: {output}")
        else:
            print(python_code)
        
        if run:
            print("\n=== Running transpiled code ===\n")
            exec(python_code, {})
            
    except TranspileError as e:
        print(f"Error: {e.message}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Runtime Error: {e}", file=sys.stderr)
        sys.exit(1)


def transpile_file(input_path: str, output: str, debug: bool, run: bool):
    if not os.path.exists(input_path):
        print(f"Error: File not found: {input_path}", file=sys.stderr)
        sys.exit(1)
    
    try:
        transpiler = Transpiler(debug=debug)
        
        with open(input_path, 'r', encoding='utf-8') as f:
            source = f.read()
        
        python_code = transpiler.transpile(source)
        
        if output:
            with open(output, 'w', encoding='utf-8') as f:
                f.write(python_code)
            print(f"Transpiled: {input_path} -> {output}")
        else:
            print(python_code)
        
        if run:
            print("\n=== Running transpiled code ===\n")
            exec(python_code, {})
            
    except TranspileError as e:
        print(f"Error: {e.message}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Runtime Error: {e}", file=sys.stderr)
        sys.exit(1)


def run_repl(debug: bool = False):
    print("PyLite REPL v1.0.0")
    print("Type 'exit' or 'quit' to exit, 'help' for help")
    print("-" * 40)
    
    transpiler = Transpiler(debug=debug)
    global_env = {}
    
    while True:
        try:
            code = input("pylite> ").strip()
            
            if not code:
                continue
            
            if code in ('exit', 'quit'):
                print("Goodbye!")
                break
            
            if code == 'help':
                print_repl_help()
                continue
            
            if code == 'debug on':
                transpiler.debug = True
                print("Debug mode enabled")
                continue
            
            if code == 'debug off':
                transpiler.debug = False
                print("Debug mode disabled")
                continue
            
            if code.startswith(':py '):
                exec(code[4:], global_env)
                continue
            
            try:
                python_code = transpiler.transpile(code)
                exec(python_code, global_env)
            except TranspileError as e:
                print(f"Error: {e.message}")
            except Exception as e:
                print(f"Runtime Error: {e}")
                
        except KeyboardInterrupt:
            print("\nUse 'exit' to quit")
        except EOFError:
            print("\nGoodbye!")
            break


def print_repl_help():
    help_text = """
PyLite REPL Commands:
  exit, quit    - Exit the REPL
  help          - Show this help message
  debug on      - Enable debug mode (show tokens and AST)
  debug off     - Disable debug mode
  :py <code>    - Execute Python code directly

PyLite Syntax Examples:
  let x = 10                    # Variable declaration
  const PI = 3.14               # Constant declaration
  
  fn add(a, b) {                # Function definition
      return a + b
  }
  
  if x > 5 {                    # If statement
      print("big")
  } else {
      print("small")
  }
  
  for i in [1, 2, 3] {          # For loop
      print(i)
  }
  
  while x > 0 {                 # While loop
      x -= 1
  }
"""
    print(help_text)


if __name__ == '__main__':
    main()
