const fs = require('fs');


const categories = [
  'Electronics', 'Books', 'Clothing', 'Home', 'Toys', 'Sports', 'Beauty', 'Automotive', 'Garden', 'Grocery', 'Kurtas', 'Jeans', 'Jackets', 'Shirts', 'Dresses', 'Footwear', 'Bags', 'Watches', 'Jewellery', 'Sunglasses', 'Fragrances', 'Skincare', 'Accessories', 'Luxury', 'Men', 'Women', 'Casual', 'Formal', 'Party'
];

// Load multi-image mapping for each category
const categoryImagesMap = require('./categoryImages.json');

function getCategoryImage(category, i) {
  const imgs = categoryImagesMap[category];
  if (Array.isArray(imgs)) {
    return imgs[i % imgs.length] + `?sig=${i}`;
  }
  return imgs + `?sig=${i}`;
}

const products = [];
for (let i = 1; i <= 1000; i++) {
  const category = categories[i % categories.length];
  products.push({
    name: `${category} Product ${i}`,
    description: `Advanced description for ${category} product ${i}.` + (i % 2 === 0 ? ' This is a featured item.' : ''),
    price: (Math.random() * 990 + 10).toFixed(2),
    image: getCategoryImage(category, i),
    category,
    stock: Math.floor(Math.random() * 200 + 1)
  });
}

fs.writeFileSync('./server/products.json', JSON.stringify(products, null, 2));
console.log('Generated 1000 advanced products with unique images.');
