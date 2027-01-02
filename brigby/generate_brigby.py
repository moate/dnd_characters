import argparse
import sys

def main():
    parser = argparse.ArgumentParser(description="Generate/render Brigby portrait description or pipeline.")
    parser.add_argument("--style", default="digital-painting", help="Art style")
    parser.add_argument("--output", default="brigby_portrait_rendered.png", help="Output path")
    args = parser.parse_args()

    print(f"Generating Brigby portrait configuration in style '{args.style}'...")
    print("Brigby: Human Barbarian 1 / Sorcerer 1 (DIY Tattoo Variant)")
    print("- Extreme close-up landscape (16:9) focusing on muscular bare chest and torso")
    print("- Randomized, rough stick-and-poke DIY tattoos based on Henry's drawings:")
    print("  * Tiny crude cloak (right shoulder)")
    print("  * Shaky squiggly wire (left chest)")
    print("  * Simple armor pieces (abdomen)")
    print("  * Lopsided dartboard target (right bicep/ribs)")
    print(f"Output target: {args.output}")

if __name__ == "__main__":
    main()
