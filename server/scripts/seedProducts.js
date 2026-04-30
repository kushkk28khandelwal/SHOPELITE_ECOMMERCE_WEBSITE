const mongoose = require('mongoose');
const Product = require('../models/Product');
const products = require('../products.json');
require('dotenv').config();

mongoose.connect(process.env.MONGO_URI || 'mongodb://localhost:27017/ecommerce')
.then(async () => {
  await Product.deleteMany({});
  await Product.insertMany(products);
  console.log('Database seeded with products!');
  mongoose.disconnect();
})
.catch((err) => {
  console.error('Seeding error:', err);
  mongoose.disconnect();
});
