import argparse
import sys

def main():
    parser = argparse.ArgumentParser(description="Generate/render Brigby portrait description or pipeline.")
    parser.add_argument("--style", default="digital-painting", help="Art style")
    parser.add_argument("--output", default="brigby_portrait_rendered.png", help="Output path")
    args = parser.parse_args()

    print(f"Generating Brigby portrait configuration in style '{args.style}'...")
    print("Brigby: Human Barbarian 1 / Sorcerer 1")
    print("- Battered crooked wizard hat with a patch")
    print("- Human face with intense expression and battle scars")
    print("- Muscular build with Deneir blue rune tattoo")
    print("- Tattered wizard robe, heavy spellbook, and battleaxe")
    print(f"Output target: {args.output}")

if __name__ == "__main__":
    main()
