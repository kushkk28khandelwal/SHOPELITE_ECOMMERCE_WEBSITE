import re

with open('client/src/data/products.js', 'r') as f:
    lines = f.readlines()

output = []
i = 0
while i < len(lines):
    line = lines[i]

    # Skip Men-Kurtas block
    if '"Men-Kurtas"' in line:
        i += 1
        while i < len(lines) and '],' not in lines[i]:
            i += 1
        i += 1  # skip the closing ],
        continue

    # Skip Women-Kurtas block
    if '"Women-Kurtas"' in line:
        i += 1
        while i < len(lines) and '],' not in lines[i]:
            i += 1
        i += 1
        continue

    # Fix unsplash URLs to picsum with unique seeds
    unsplash_match = re.search(r'https://images\.unsplash\.com/photo-[a-z0-9]+', line)
    if unsplash_match:
        # Replace entire URL up to closing quote
        line = re.sub(
            r'https://images\.unsplash\.com/photo-[a-z0-9]+[^"]*',
            lambda m: f"https://picsum.photos/seed/elite{hash(m.group(0)) % 10000:04d}/500/600",
            line
        )

    output.append(line)
    i += 1

content = ''.join(output)

# Remove kurtas from V
content = re.sub(r'\s+kurtas:\s*\[[^\]]+\],\n', '\n', content)

# Remove kurtas from B  
content = re.sub(r'\s+kurtas:\s*\[[^\]]+\],\n', '\n', content)

# Remove all Kurtas categoryMap entries
content = re.sub(r'\s+\{ gender:"(?:Men|Women)",\s+category:"Kurtas"[^\}]+\},\n', '\n', content)

# Fix generateProducts image logic
old_logic = '''      const sep = base.img.includes('?') ? '&' : '?';
      let image = base.img;
      if (base.img.includes('unsplash.com')) {
        image = `${base.img}${sep}auto=format&fit=crop&w=500&h=600&q=80&sig=${uid}`;
      } else if (base.img.includes('dummyjson.com')) {
        image = `${base.img}${sep}sig=${uid}`;
      } else {
        image = `${base.img}${sep}sig=${uid}`;
      }'''

new_logic = '''      let image = base.img;
      if (base.img.includes('picsum.photos')) {
        image = base.img; // Already has unique seed
      } else if (base.img.includes('dummyjson.com')) {
        const sep = base.img.includes('?') ? '&' : '?';
        image = `${base.img}${sep}sig=${uid}`;
      }'''

content = content.replace(old_logic, new_logic)

# Add CoatPants RAW before Accessories
coatpants_raw = '''  "CoatPants": [
    { name: "Classic Navy Coat Pant",       img: "https://picsum.photos/seed/coat01/500/600" },
    { name: "Charcoal Grey Formal Suit",    img: "https://picsum.photos/seed/coat02/500/600" },
    { name: "Black Tuxedo Set",             img: "https://picsum.photos/seed/coat03/500/600" },
    { name: "Beige Linen Coat Pant",        img: "https://picsum.photos/seed/coat04/500/600" },
    { name: "Burgundy Velvet Blazer",       img: "https://picsum.photos/seed/coat05/500/600" },
    { name: "Slate Blue Three Piece",       img: "https://picsum.photos/seed/coat06/500/600" },
    { name: "Olive Green Casual Suit",      img: "https://picsum.photos/seed/coat07/500/600" },
    { name: "Cream White Summer Coat",      img: "https://picsum.photos/seed/coat08/500/600" },
    { name: "Maroon Wedding Suit",          img: "https://picsum.photos/seed/coat09/500/600" },
    { name: "Midnight Blue Dinner Jacket",  img: "https://picsum.photos/seed/coat10/500/600" },
  ],
'''
content = content.replace('  "Accessories": [', coatpants_raw + '  "Accessories": [')

# Add coatpants to V (before accessory)
coatpants_v = '  coatpants: ["Slim Fit","Regular Fit","Tailored","Modern Fit","Classic Fit","Contemporary","Signature","Executive","Premium","Elite","Heritage","Urban","Metro","Refined","Dapper"],\n'
content = content.replace('  accessory:', coatpants_v + '  accessory:')

# Add coatpants to B (before accessory)
coatpants_b = '  coatpants: ["Van Heusen","Peter England","Arrow","Louis Philippe","Blackberrys","Allen Solly","Park Avenue","Raymond","Zodiac","John Players"],\n'
content = content.replace('  accessory:', coatpants_b + '  accessory:')

# Add CoatPants to categoryMap before ACCESSORIES
coatpants_map = '''  // COATPANTS
  { gender:"Men",   category:"CoatPants", type:"Formal",  tier:"regular", brands:B.coatpants, raw:RAW["CoatPants"], variants:V.coatpants, sizes:["36","38","40","42","44","46"],  priceMin:2999,  priceMax:9999 },
  { gender:"Men",   category:"CoatPants", type:"Party",   tier:"regular", brands:B.coatpants, raw:RAW["CoatPants"], variants:V.coatpants, sizes:["36","38","40","42","44","46"],  priceMin:3999,  priceMax:12999 },
  { gender:"Men",   category:"CoatPants", type:"Casual",  tier:"regular", brands:B.coatpants, raw:RAW["CoatPants"], variants:V.coatpants, sizes:["36","38","40","42","44","46"],  priceMin:2499,  priceMax:7999 },
  { gender:"Women", category:"CoatPants", type:"Formal",  tier:"regular", brands:B.coatpants, raw:RAW["CoatPants"], variants:V.coatpants, sizes:["32","34","36","38","40","42"],  priceMin:2499,  priceMax:8999 },
  { gender:"Women", category:"CoatPants", type:"Party",   tier:"regular", brands:B.coatpants, raw:RAW["CoatPants"], variants:V.coatpants, sizes:["32","34","36","38","40","42"],  priceMin:3499,  priceMax:11999 },
  { gender:"Women", category:"CoatPants", type:"Casual",  tier:"regular", brands:B.coatpants, raw:RAW["CoatPants"], variants:V.coatpants, sizes:["32","34","36","38","40","42"],  priceMin:1999,  priceMax:6999 },
'''
content = content.replace('  // ACCESSORIES', coatpants_map + '  // ACCESSORIES')

with open('client/src/data/products.js', 'w') as f:
    f.write(content)

print("products.js updated successfully!")

