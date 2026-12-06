#!/usr/bin/env python3
"""One Perfect Dish: Rendang Daging (Minangkabau, West Sumatra).

Pure stdlib. Writes the recipe text to entry.txt in the output directory:
$MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os

RECIPE = """RENDANG DAGING - Minangkabau, West Sumatra
Beef slow-braised in coconut milk, galangal and chillies until the sauce turns dark and oily and the meat yields.

Serves 4. Ingredients: 600 g beef chuck in 4 cm cubes; 400 ml coconut milk; 2 stalks lemongrass, bruised; 3 cm galangal, sliced; 2 bay leaves; 1 turmeric leaf; 5 shallots; 3 garlic cloves; 6 dried red chillies, soaked; 2 cm ginger; 1 tbsp tamarind water; 1 tsp salt; 1 tsp palm sugar.

1. Blend shallots, garlic, chillies and ginger with a splash of coconut milk to a smooth paste.
2. Simmer the paste in the remaining coconut milk over medium heat for 5 minutes until fragrant.
3. Add beef, lemongrass, galangal, bay and turmeric leaves; stir to coat.
4. Simmer on low heat 2.5 hours, stirring often, until the milk reduces and the oil splits.
5. Season with tamarind, salt and palm sugar; cook 15 minutes more until the beef is dark brown, shreds with a fork, and the sauce clings thick. Rest 10 minutes; serve with steamed rice."""

OUTPUT_FILENAME = "entry.txt"


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    text = RECIPE.strip() + "\n"
    out_path = os.path.join(output_dir(), OUTPUT_FILENAME)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    print("Wrote %d characters to %s" % (len(text), out_path))


if __name__ == "__main__":
    main()
