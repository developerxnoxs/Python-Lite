"""
Command-line interface for PyLite transpiler
"""
import argparse
import sys
import os
import time
from .transpiler import Transpiler, TranspileError


SAFE_BUILTINS = {
    '__build_class__': __builtins__['__build_class__'] if isinstance(__builtins__, dict) else getattr(__builtins__, '__build_class__'),
    '__name__': '__main__',
    'abs': abs,
    'all': all,
    'any': any,
    'bool': bool,
    'callable': callable,
    'chr': chr,
    'dict': dict,
    'divmod': divmod,
    'enumerate': enumerate,
    'filter': filter,
    'float': float,
    'frozenset': frozenset,
    'getattr': getattr,
    'hasattr': hasattr,
    'hash': hash,
    'hex': hex,
    'id': id,
    'input': input,
    'int': int,
    'isinstance': isinstance,
    'issubclass': issubclass,
    'iter': iter,
    'len': len,
    'list': list,
    'map': map,
    'max': max,
    'min': min,
    'next': next,
    'object': object,
    'oct': oct,
    'ord': ord,
    'pow': pow,
    'print': print,
    'property': property,
    'range': range,
    'repr': repr,
    'reversed': reversed,
    'round': round,
    'set': set,
    'setattr': setattr,
    'slice': slice,
    'sorted': sorted,
    'staticmethod': staticmethod,
    'str': str,
    'sum': sum,
    'super': super,
    'tuple': tuple,
    'type': type,
    'vars': vars,
    'zip': zip,
    'True': True,
    'False': False,
    'None': None,
    'Exception': Exception,
    'ValueError': ValueError,
    'TypeError': TypeError,
    'KeyError': KeyError,
    'IndexError': IndexError,
    'AttributeError': AttributeError,
    'ZeroDivisionError': ZeroDivisionError,
    'RuntimeError': RuntimeError,
    'StopIteration': StopIteration,
}


def create_safe_globals():
    """Create a restricted globals dictionary for safer code execution."""
    safe_globals = {'__builtins__': SAFE_BUILTINS.copy()}
    return safe_globals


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
        version='%(prog)s 2.0.0'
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
    
    parser.add_argument(
        '-w', '--watch',
        action='store_true',
        help='Watch file for changes and auto-recompile'
    )
    
    parser.add_argument(
        '--unsafe',
        action='store_true',
        help='Allow unrestricted code execution (use with caution)'
    )
    
    args = parser.parse_args()
    
    if args.repl:
        run_repl(args.debug, args.unsafe)
        return
    
    if args.code:
        transpile_code(args.code, args.output, args.debug, args.run, args.unsafe)
        return
    
    if not args.input:
        parser.print_help()
        sys.exit(1)
    
    if args.watch:
        watch_file(args.input, args.output, args.debug, args.run, args.unsafe)
    else:
        transpile_file(args.input, args.output, args.debug, args.run, args.unsafe)


def transpile_code(code: str, output: str, debug: bool, run: bool, unsafe: bool = False):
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
            if unsafe:
                exec(python_code, {})
            else:
                safe_globals = create_safe_globals()
                exec(python_code, safe_globals)
            
    except TranspileError as e:
        print(f"Error: {e.message}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Runtime Error: {e}", file=sys.stderr)
        sys.exit(1)


def transpile_file(input_path: str, output: str, debug: bool, run: bool, unsafe: bool = False):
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
            if unsafe:
                exec(python_code, {})
            else:
                safe_globals = create_safe_globals()
                exec(python_code, safe_globals)
            
    except TranspileError as e:
        print(f"Error: {e.message}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Runtime Error: {e}", file=sys.stderr)
        sys.exit(1)


def watch_file(input_path: str, output: str, debug: bool, run: bool, unsafe: bool = False):
    """Watch a file for changes and auto-recompile."""
    if not os.path.exists(input_path):
        print(f"Error: File not found: {input_path}", file=sys.stderr)
        sys.exit(1)
    
    print(f"Watching {input_path} for changes... (Ctrl+C to stop)")
    last_mtime = 0
    
    try:
        while True:
            try:
                current_mtime = os.path.getmtime(input_path)
                if current_mtime != last_mtime:
                    last_mtime = current_mtime
                    print(f"\n[{time.strftime('%H:%M:%S')}] File changed, recompiling...")
                    
                    try:
                        transpiler = Transpiler(debug=debug)
                        with open(input_path, 'r', encoding='utf-8') as f:
                            source = f.read()
                        
                        python_code = transpiler.transpile(source)
                        
                        if output:
                            with open(output, 'w', encoding='utf-8') as f:
                                f.write(python_code)
                            print(f"Transpiled: {input_path} -> {output}")
                        
                        if run:
                            print("\n=== Running transpiled code ===\n")
                            if unsafe:
                                exec(python_code, {})
                            else:
                                safe_globals = create_safe_globals()
                                exec(python_code, safe_globals)
                        
                        print("Compilation successful!")
                        
                    except TranspileError as e:
                        print(f"Error: {e.message}", file=sys.stderr)
                    except Exception as e:
                        print(f"Runtime Error: {e}", file=sys.stderr)
                
                time.sleep(0.5)
                
            except FileNotFoundError:
                print(f"File {input_path} was deleted. Waiting for it to reappear...")
                time.sleep(1)
                
    except KeyboardInterrupt:
        print("\nStopped watching.")


def run_repl(debug: bool = False, unsafe: bool = False):
    print("PyLite REPL v2.0.0")
    if not unsafe:
        print("Running in SAFE mode (restricted builtins)")
    else:
        print("WARNING: Running in UNSAFE mode!")
    print("Type 'exit' or 'quit' to exit, 'help' for help")
    print("-" * 40)
    
    transpiler = Transpiler(debug=debug)
    
    if unsafe:
        global_env = {}
    else:
        global_env = create_safe_globals()
    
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
            
            if code == 'clear':
                if unsafe:
                    global_env = {}
                else:
                    global_env = create_safe_globals()
                print("Environment cleared")
                continue
            
            if code == 'vars':
                user_vars = {k: v for k, v in global_env.items() 
                           if not k.startswith('_') and k != '__builtins__'}
                if user_vars:
                    for name, value in user_vars.items():
                        print(f"  {name} = {repr(value)}")
                else:
                    print("  (no variables defined)")
                continue
            
            if code.startswith(':py '):
                if unsafe:
                    exec(code[4:], global_env)
                else:
                    print("Python execution disabled in safe mode. Use --unsafe flag.")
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
  clear         - Clear all defined variables
  vars          - Show all defined variables
  :py <code>    - Execute Python code directly (unsafe mode only)

PyLite Syntax Examples:
  let x = 10                    # Variable declaration
  const PI = 3.14               # Constant declaration
  
  fn add(a, b) {                # Function definition
      return a + b
  }
  
  fn square(x) -> int {         # Function with type hint
      return x * x
  }
  
  if x > 5 {                    # If statement
      print("big")
  } else {
      print("small")
  }
  
  for i in range(10) {          # For loop with range
      print(i)
  }
  
  while x > 0 {                 # While loop
      x -= 1
  }
  
  try {                         # Try-except block
      risky_operation()
  } except {
      print("Error occurred")
  }
  
  let double = |x| x * 2        # Lambda expression
  
  let squares = [x**2 for x in range(5)]  # List comprehension
"""
    print(help_text)


if __name__ == '__main__':
    main()
