import argparse
import sys

def main():
    parser = argparse.ArgumentParser(description="Generate and render Brigby character portraits deterministically.")
    parser.add_argument("--variant", choices=["standard", "torso-closeup"], default="standard", help="Portrait variant")
    parser.add_argument("--style", default="digital-painting", help="Art style")
    parser.add_argument("--output", default="brigby_portrait_3.jpg", help="Output path")
    args = parser.parse_args()

    print(f"Generating Brigby portrait variant '{args.variant}' in style '{args.style}'...")
    print("Character: Brigby (Human Barbarian 1 / Sorcerer 1)")
    print("- Battered crooked pointy wizard's hat with a patch")
    print("- Rugged human face with battle scars and blue Deneir neck/facial marking")
    print("- Tattered threadbare wizard robes over a scarred, muscular torso")
    print("- Heavy metal-bound spellbook and simple axe")
    
    if args.variant == "standard":
        print("- Visible amateurish DIY stick-and-poke tattoos from Henry's drawings:")
        print("  * Tiny crude cloak on exposed right shoulder/collarbone")
        print("  * Lopsided dartboard target on right arm/bicep")
    elif args.variant == "back":
        print("- Extreme close-up landscape (16:9) back view:")
        print("  * Large detailed blue tattoo of Deneir's insignia (eye above open book with sunburst rays) centered on upper back")
    else:
        print("- Extreme close-up landscape (16:9) torso view with all 4 randomized DIY tattoos:")
        print("  * Tiny crude cloak, shaky squiggly wire, simple armor pieces, lopsided dartboard target")

    print(f"Output target: {args.output}")

if __name__ == "__main__":
    main()
