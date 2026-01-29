#!/usr/bin/env python3

import argparse
import os
from datetime import datetime


def c_to_f(celsius: float) -> float:
    return celsius * 9.0 / 5.0 + 32.0


def log_temperature(celsius: float, fahrenheit: float) -> None:
    """Write temperature conversion to temperature_log.txt"""
    log_file = '/workspaces/BIO_PROJECT_DEMO/logs/temperature_log.txt'
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_entry = f"[{timestamp}] {celsius}°C = {fahrenheit:.2f}°F\n"
    
    with open(log_file, 'a') as f:
        f.write(log_entry)


def main() -> None:
    parser = argparse.ArgumentParser(description='Convert Celsius to Fahrenheit')
    parser.add_argument('celsius', nargs='?', type=float, help='Temperature in Celsius')
    args = parser.parse_args()

    if args.celsius is None:
        try:
            s = input('Enter temperature in Celsius: ').strip()
            c = float(s)
        except Exception:
            print('Invalid input. Please provide a numeric value.')
            raise SystemExit(1)
    else:
        c = args.celsius

    f = c_to_f(c)
    result = f"{c}°C = {f:.2f}°F"
    print(result)
    
    # Log the conversion to temperature_log.txt
    log_temperature(c, f)
    
    # Write result to file if output directory exists
    output_dir = '/app/output'
    if os.path.exists(output_dir):
        output_file = os.path.join(output_dir, 'result.txt')
        with open(output_file, 'w') as file:
            file.write(result + '\n')
        print(f"Result saved to {output_file}")


if __name__ == '__main__':
    main()
