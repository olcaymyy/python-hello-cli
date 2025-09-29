#!/usr/bin/env python3
import argparse

def main():
    parser = argparse.ArgumentParser(description='Merhaba CLI')
    parser.add_argument('--name', '-n', default='Dünya', help='Adınız')
    args = parser.parse_args()
    print(f"Merhaba, {args.name}!")

if __name__ == '__main__':
    main()
