import re

with open('client/src/data/products.js', 'r') as f:
    content = f.read()

# Real product image URLs organized by category
PRODUCT_IMAGES = {
    "Jeans": [
        "https://cdn.dummyjson.com/product-images/mens-shirts/man-plaid-shirt/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/mens-shirts/men-check-shirt/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/mens-shirts/blue-&-black-check-shirt/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/mens-shirts/gigabyte-aorus-men-tshirt/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/mens-shirts/man-short-sleeve-shirt/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/tops/blue-frock/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/tops/gray-dress/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/tops/tartan-dress/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/tops/short-frock/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-dresses/black-women's-gown/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-dresses/corset-with-black-skirt/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-dresses/dress-pea/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-dresses/marni-red-&-black-suit/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-dresses/corset-leather-with-skirt/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/tops/girl-summer-dress/thumbnail.webp",
    ],
    "CoatPants": [
        "https://cdn.dummyjson.com/product-images/mens-watches/rolex-submariner-watch/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/mens-watches/rolex-cellini-moonphase/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/mens-watches/longines-master-collection/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/mens-watches/rolex-datejust/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/mens-watches/brown-leather-belt-watch/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-watches/rolex-datejust-women/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-watches/iwc-ingenieur-automatic-steel/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-watches/rolex-cellini-moonphase/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-watches/watch-gold-for-women/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-watches/women's-wrist-watch/thumbnail.webp",
    ],
    "Jackets": [
        "https://cdn.dummyjson.com/product-images/womens-bags/prada-women-bag/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-bags/blue-women's-handbag/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-bags/heshe-women's-leather-bag/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-bags/women-handbag-black/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-bags/white-faux-leather-backpack/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/mens-shoes/nike-air-jordan-1-red-and-black/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/mens-shoes/puma-future-rider-trainers/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/mens-shoes/nike-baseball-cleats/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-shoes/calvin-klein-heel-shoes/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-shoes/golden-shoes-woman/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-shoes/red-shoes/thumbnail.webp",
        "https://cdn.dummyjson.com/product-images/womens-shoes/pampi-shoes/thumbnail.webp",
    ],
}

# For Jeans section - replace with real product images
jeans_block = re.search(r'"Jeans": \[([^\]]+)\]', content, re.DOTALL)
if jeans_block:
    lines = jeans_block.group(1).strip().split('\n')
    new_lines = []
    for i, line in enumerate(lines):
        line = line.strip()
        if line and line.startswith('{ name:'):
            # Extract name
            name_match = re.search(r'name: "([^"]+)"', line)
            if name_match:
                name = name_match.group(1)
                img = PRODUCT_IMAGES["Jeans"][i % len(PRODUCT_IMAGES["Jeans"])]
                new_lines.append(f'    {{ name: "{name}", img: "{img}" }},')
    new_jeans = '  "Jeans": [\n' + '\n'.join(new_lines) + '\n  ],'
    content = content[:jeans_block.start()] + new_jeans + content[jeans_block.end():]

# For CoatPants section - already in script from before, but verify
coat_block = re.search(r'"CoatPants": \[([^\]]+)\]', content, re.DOTALL)
if coat_block:
    lines = coat_block.group(1).strip().split('\n')
    new_lines = []
    for i, line in enumerate(lines):
        line = line.strip()
        if line and line.startswith('{ name:'):
            name_match = re.search(r'name: "([^"]+)"', line)
            if name_match:
                name = name_match.group(1)
                img = PRODUCT_IMAGES["CoatPants"][i % len(PRODUCT_IMAGES["CoatPants"])]
                new_lines.append(f'    {{ name: "{name}", img: "{img}" }},')
    new_coat = '  "CoatPants": [\n' + '\n'.join(new_lines) + '\n  ],'
    content = content[:coat_block.start()] + new_coat + content[coat_block.end():]

# For Jackets section
jacket_block = re.search(r'"Jackets": \[([^\]]+)\]', content, re.DOTALL)
if jacket_block:
    lines = jacket_block.group(1).strip().split('\n')
    new_lines = []
    for i, line in enumerate(lines):
        line = line.strip()
        if line and line.startswith('{ name:'):
            name_match = re.search(r'name: "([^"]+)"', line)
            if name_match:
                name = name_match.group(1)
                img = PRODUCT_IMAGES["Jackets"][i % len(PRODUCT_IMAGES["Jackets"])]
                new_lines.append(f'    {{ name: "{name}", img: "{img}" }},')
    new_jacket = '  "Jackets": [\n' + '\n'.join(new_lines) + '\n  ],'
    content = content[:jacket_block.start()] + new_jacket + content[jacket_block.end():]

# Also fix any remaining picsum URLs anywhere else
content = re.sub(r'https://picsum\.photos/seed/[^/]+/\d+/\d+', 'https://cdn.dummyjson.com/product-images/mens-watches/rolex-datejust/thumbnail.webp', content)

with open('client/src/data/products.js', 'w') as f:
    f.write(content)

print("All images updated to real product images!")
