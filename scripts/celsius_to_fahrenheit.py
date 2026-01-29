#!/usr/bin/env python3

import argparse


def c_to_f(celsius: float) -> float:
    return celsius * 9.0 / 5.0 + 32.0


def main() -> None:
    parser = argparse.ArgumentParser(description='Convert Celsius to Fahrenheit.')
    parser.add_argument('celsius', nargs='?', type=float, help='Temperature in Celsius')
    args = parser.parse_args()

    if args.celsius is None:
        try:
            user_in = input('Enter temperature in Celsius: ').strip()
            c = float(user_in)
        except Exception:
            print('Invalid input. Please provide a numeric value.')
            raise SystemExit(1)
    else:
        c = args.celsius

    f = c_to_f(c)
    print(f"{c}°C = {f:.2f}°F")


if __name__ == '__main__':
    main()
