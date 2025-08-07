import React, { useState } from 'react';

// Mock Data
const categories = [
  { id: 1, name: 'Mobiles', icon: '📱', image: 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1NzZ8MHwxfHNlYXJjaHwxfHxtb2JpbGUlMjBwaG9uZXxlbnwwfHx8Ymx1ZXwxNzU0NTczOTI5fDA&ixlib=rb-4.1.0&q=85' },
  { id: 2, name: 'Electronics', icon: '🎧', image: 'https://images.unsplash.com/photo-1614860243518-c12eb2fdf66c?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzh8MHwxfHNlYXJjaHwyfHxlbGVjdHJvbmljc3xlbnwwfHx8Ymx1ZXwxNzU0NTczOTM5fDA&ixlib=rb-4.1.0&q=85' },
  { id: 3, name: 'Fashion', icon: '👕', image: 'https://images.unsplash.com/photo-1496747611176-843222e1e57c?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1ODB8MHwxfHNlYXJjaHwyfHxmYXNoaW9ufGVufDB8fHxibHVlfDE3NTQ1NzM5NTF8MA&ixlib=rb-4.1.0&q=85' },
  { id: 4, name: 'Home & Kitchen', icon: '🏠', image: 'https://images.pexels.com/photos/4700397/pexels-photo-4700397.jpeg' },
  { id: 5, name: 'Laptops', icon: '💻', image: 'https://images.unsplash.com/photo-1523398845774-0d176ba6fd41?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDF8MHwxfHNlYXJjaHwyfHxsYXB0b3B8ZW58MHx8fGJsdWV8MTc1NDU3MzkzNXww&ixlib=rb-4.1.0&q=85' },
  { id: 6, name: 'Watches', icon: '⌚', image: 'https://images.unsplash.com/photo-1546868871-7041f2a55e12?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2Mzl8MHwxfHNlYXJjaHwxfHx3YXRjaHxlbnwwfHx8Ymx1ZXwxNzU0NTczOTU2fDA&ixlib=rb-4.1.0&q=85' },
];

const products = [
  {
    id: 1,
    name: 'iPhone 16',
    price: 59999,
    originalPrice: 69999,
    discount: 14,
    rating: 4.5,
    reviews: 1247,
    image: 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1NzZ8MHwxfHNlYXJjaHwxfHxtb2JpbGUlMjBwaG9uZXxlbnwwfHx8Ymx1ZXwxNzU0NTczOTI5fDA&ixlib=rb-4.1.0&q=85',
    category: 'Mobiles',
    description: 'Latest iPhone with A18 processor and Dynamic Island technology',
    features: ['A18 Chip', '128GB Storage', 'Dual Camera', '5G Ready']
  },
  {
    id: 2,
    name: 'Samsung Galaxy S24 FE',
    price: 35999,
    originalPrice: 42999,
    discount: 16,
    rating: 4.3,
    reviews: 892,
    image: 'https://images.unsplash.com/photo-1551721434-8b94ddff0e6d?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1NzZ8MHwxfHNlYXJjaHwzfHxtb2JpbGUlMjBwaG9uZXxlbnwwfHx8Ymx1ZXwxNzU0NTczOTI5fDA&ixlib=rb-4.1.0&q=85',
    category: 'Mobiles',
    description: '120Hz display with Snapdragon 8 Gen 2 chip',
    features: ['120Hz AMOLED', '8GB RAM', 'Triple Camera', 'Fast Charging']
  },
  {
    id: 3,
    name: 'MacBook Pro 16"',
    price: 189999,
    originalPrice: 199999,
    discount: 5,
    rating: 4.7,
    reviews: 456,
    image: 'https://images.unsplash.com/photo-1566476927456-446189d7b1ca?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDF8MHwxfHNlYXJjaHw0fHxsYXB0b3B8ZW58MHx8fGJsdWV8MTc1NDU3MzkzNXww&ixlib=rb-4.1.0&q=85',
    category: 'Laptops',
    description: 'Professional laptop with M3 Pro chip and stunning display',
    features: ['M3 Pro Chip', '18GB RAM', 'Liquid Retina XDR', '22hr Battery']
  },
  {
    id: 4,
    name: 'Sony WH-1000XM5',
    price: 24999,
    originalPrice: 29999,
    discount: 17,
    rating: 4.6,
    reviews: 2134,
    image: 'https://images.unsplash.com/photo-1614860243518-c12eb2fdf66c?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzh8MHwxfHNlYXJjaHwyfHxlbGVjdHJvbmljc3xlbnwwfHx8Ymx1ZXwxNzU0NTczOTM5fDA&ixlib=rb-4.1.0&q=85',
    category: 'Electronics',
    description: 'Industry-leading noise canceling headphones',
    features: ['ANC Technology', '30hr Battery', 'Quick Charge', 'Touch Controls']
  },
  {
    id: 5,
    name: 'Apple Watch Series 9',
    price: 41999,
    originalPrice: 45999,
    discount: 9,
    rating: 4.4,
    reviews: 678,
    image: 'https://images.unsplash.com/photo-1546868871-7041f2a55e12?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2Mzl8MHwxfHNlYXJjaHwxfHx3YXRjaHxlbnwwfHx8Ymx1ZXwxNzU0NTczOTU2fDA&ixlib=rb-4.1.0&q=85',
    category: 'Watches',
    description: 'Advanced smartwatch with health monitoring',
    features: ['ECG & Blood O2', 'Always-On Display', 'Water Resistant', 'Fitness Tracking']
  },
  {
    id: 6,
    name: 'Fashion Dress',
    price: 1499,
    originalPrice: 2999,
    discount: 50,
    rating: 4.2,
    reviews: 534,
    image: 'https://images.unsplash.com/photo-1496747611176-843222e1e57c?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1ODB8MHwxfHNlYXJjaHwyfHxmYXNoaW9ufGVufDB8fHxibHVlfDE3NTQ1NzM5NTF8MA&ixlib=rb-4.1.0&q=85',
    category: 'Fashion',
    description: 'Trendy floral dress for casual and formal occasions',
    features: ['Cotton Blend', 'Machine Washable', 'Size S-XL', 'Free Returns']
  },
];

const deals = [
  {
    id: 1,
    title: 'Mobile Bonanza',
    subtitle: 'Up to 40% Off',
    image: 'https://images.unsplash.com/photo-1551817958-20204d6ab212?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1NzZ8MHwxfHNlYXJjaHw0fHxtb2JpbGUlMjBwaG9uZXxlbnwwfHx8Ymx1ZXwxNzU0NTczOTI5fDA&ixlib=rb-4.1.0&q=85'
  },
  {
    id: 2,
    title: 'Laptop Paradise',
    subtitle: 'Starting ₹25,999',
    image: 'https://images.unsplash.com/photo-1523398845774-0d176ba6fd41?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDF8MHwxfHNlYXJjaHwyfHxsYXB0b3B8ZW58MHx8fGJsdWV8MTc1NDU3MzkzNXww&ixlib=rb-4.1.0&q=85'
  },
  {
    id: 3,
    title: 'Audio Fest',
    subtitle: 'Min 60% Off',
    image: 'https://images.unsplash.com/photo-1577174881658-0f30ed549adc?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2MzR8MHwxfHNlYXJjaHwxfHxoZWFkcGhvbmVzfGVufDB8fHxibHVlfDE3NTQ1NzM5NDZ8MA&ixlib=rb-4.1.0&q=85'
  },
  {
    id: 4,
    title: 'Fashion Sale',
    subtitle: 'Up to 80% Off',
    image: 'https://images.unsplash.com/photo-1532675432006-329c6fed7045?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1ODB8MHwxfHNlYXJjaHwzfHxmYXNoaW9ufGVufDB8fHxibHVlfDE3NTQ1NzM5NTF8MA&ixlib=rb-4.1.0&q=85'
  },
];

// Header Component
export const Header = ({ cartItems, setIsCartOpen, setCurrentPage }) => {
  const [searchQuery, setSearchQuery] = useState('');
  
  const cartItemCount = cartItems.reduce((total, item) => total + item.quantity, 0);

  return (
    <header className="bg-blue-600 text-white shadow-lg">
      <div className="container mx-auto px-4 py-3">
        <div className="flex items-center justify-between">
          {/* Logo */}
          <div 
            className="flex items-center space-x-2 cursor-pointer hover:opacity-80"
            onClick={() => setCurrentPage('home')}
          >
            <div className="bg-white text-blue-600 px-3 py-1 rounded font-bold text-xl">
              Flipkart
            </div>
            <span className="text-xs italic">Explore Plus</span>
          </div>

          {/* Search Bar */}
          <div className="flex-1 max-w-2xl mx-8">
            <div className="relative">
              <input
                type="text"
                placeholder="Search for products, brands and more"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="w-full px-4 py-2 rounded-md text-gray-800 focus:outline-none focus:ring-2 focus:ring-blue-300"
              />
              <button className="absolute right-2 top-2 text-blue-600 hover:text-blue-800">
                <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
                </svg>
              </button>
            </div>
          </div>

          {/* Right Section */}
          <div className="flex items-center space-x-6">
            <button className="hover:bg-blue-700 px-4 py-2 rounded transition-colors">
              Login
            </button>
            <button className="hover:bg-blue-700 px-4 py-2 rounded transition-colors">
              Become a Seller
            </button>
            <button className="hover:bg-blue-700 px-4 py-2 rounded transition-colors">
              More ⌄
            </button>
            <button 
              onClick={() => setIsCartOpen(true)}
              className="relative hover:bg-blue-700 px-4 py-2 rounded transition-colors flex items-center space-x-1"
            >
              <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4m2.6 8L6 9H3m4 4v6a1 1 0 001 1h8a1 1 0 001-1v-6M9 17h6" />
              </svg>
              <span>Cart</span>
              {cartItemCount > 0 && (
                <span className="absolute -top-2 -right-1 bg-red-500 text-white text-xs rounded-full h-5 w-5 flex items-center justify-center">
                  {cartItemCount}
                </span>
              )}
            </button>
          </div>
        </div>
      </div>
    </header>
  );
};

// Navigation Component
export const Navigation = () => {
  const navItems = [
    'Electronics', 'TVs & Appliances', 'Men', 'Women', 'Baby & Kids', 
    'Home & Furniture', 'Sports, Books & More', 'Flights', 'Offer Zone'
  ];

  return (
    <nav className="bg-white border-b shadow-sm">
      <div className="container mx-auto px-4">
        <div className="flex items-center space-x-8 py-3 text-sm overflow-x-auto">
          {navItems.map((item, index) => (
            <button 
              key={index} 
              className="text-gray-700 hover:text-blue-600 whitespace-nowrap transition-colors font-medium"
            >
              {item}
            </button>
          ))}
        </div>
      </div>
    </nav>
  );
};

// Hero Banner Component
export const HeroBanner = () => {
  const [currentSlide, setCurrentSlide] = useState(0);
  
  const banners = [
    {
      id: 1,
      title: 'Big Billion Days',
      subtitle: 'Biggest Sale of the Year',
      image: 'https://images.unsplash.com/photo-1573164574230-db1d5e960238?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2MzR8MHwxfHNlYXJjaHw0fHxlY29tbWVyY2V8ZW58MHx8fGJsdWV8MTc1NDU3MzkyNXww&ixlib=rb-4.1.0&q=85',
      cta: 'Shop Now'
    },
    {
      id: 2,
      title: 'Mobile Bonanza',
      subtitle: 'Up to 40% Off on Smartphones',
      image: 'https://images.pexels.com/photos/6995253/pexels-photo-6995253.jpeg',
      cta: 'Explore Deals'
    }
  ];

  return (
    <section className="relative bg-gradient-to-r from-blue-50 to-blue-100 py-8">
      <div className="container mx-auto px-4">
        <div className="relative overflow-hidden rounded-lg bg-white shadow-lg">
          <div className="flex transition-transform duration-500 ease-in-out" 
               style={{ transform: `translateX(-${currentSlide * 100}%)` }}>
            {banners.map((banner) => (
              <div key={banner.id} className="w-full flex-shrink-0">
                <div className="flex items-center h-64 bg-gradient-to-r from-blue-600 to-purple-600">
                  <div className="flex-1 text-white px-8">
                    <h1 className="text-4xl font-bold mb-4">{banner.title}</h1>
                    <p className="text-xl mb-6">{banner.subtitle}</p>
                    <button className="bg-white text-blue-600 px-8 py-3 rounded-lg font-semibold hover:bg-gray-100 transition-colors">
                      {banner.cta}
                    </button>
                  </div>
                  <div className="flex-1">
                    <img 
                      src={banner.image} 
                      alt={banner.title}
                      className="w-full h-full object-cover rounded-r-lg"
                    />
                  </div>
                </div>
              </div>
            ))}
          </div>
          
          {/* Navigation Dots */}
          <div className="absolute bottom-4 left-1/2 transform -translate-x-1/2 flex space-x-2">
            {banners.map((_, index) => (
              <button
                key={index}
                onClick={() => setCurrentSlide(index)}
                className={`w-3 h-3 rounded-full transition-colors ${
                  currentSlide === index ? 'bg-white' : 'bg-white/50'
                }`}
              />
            ))}
          </div>
        </div>
      </div>
    </section>
  );
};

// Category Section Component
export const CategorySection = () => {
  return (
    <section className="py-8 bg-white">
      <div className="container mx-auto px-4">
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
          {categories.map((category) => (
            <div 
              key={category.id} 
              className="text-center group cursor-pointer bg-white rounded-lg shadow-sm hover:shadow-md transition-all duration-300 p-4"
            >
              <div className="w-16 h-16 mx-auto mb-3 overflow-hidden rounded-full">
                <img 
                  src={category.image} 
                  alt={category.name}
                  className="w-full h-full object-cover group-hover:scale-110 transition-transform duration-300"
                />
              </div>
              <span className="text-xl mb-2 block">{category.icon}</span>
              <h3 className="text-sm font-medium text-gray-800 group-hover:text-blue-600 transition-colors">
                {category.name}
              </h3>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

// Deals Section Component
export const DealsSection = () => {
  return (
    <section className="py-8 bg-gray-50">
      <div className="container mx-auto px-4">
        <h2 className="text-2xl font-bold text-gray-800 mb-6">Best Deals</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {deals.map((deal) => (
            <div 
              key={deal.id} 
              className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-lg transition-shadow cursor-pointer group"
            >
              <div className="relative h-48 overflow-hidden">
                <img 
                  src={deal.image} 
                  alt={deal.title}
                  className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-black/50 to-transparent" />
                <div className="absolute bottom-4 left-4 text-white">
                  <h3 className="font-bold text-lg">{deal.title}</h3>
                  <p className="text-sm">{deal.subtitle}</p>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

// Product Grid Component
export const ProductGrid = ({ onProductClick, onAddToCart }) => {
  return (
    <section className="py-8 bg-white">
      <div className="container mx-auto px-4">
        <h2 className="text-2xl font-bold text-gray-800 mb-6">Featured Products</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
          {products.map((product) => (
            <div 
              key={product.id} 
              className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-lg transition-all duration-300 border group"
            >
              <div 
                className="relative cursor-pointer"
                onClick={() => onProductClick(product)}
              >
                <img 
                  src={product.image} 
                  alt={product.name}
                  className="w-full h-48 object-cover group-hover:scale-105 transition-transform duration-300"
                />
                {product.discount > 0 && (
                  <div className="absolute top-2 left-2 bg-green-500 text-white px-2 py-1 text-xs font-semibold rounded">
                    {product.discount}% off
                  </div>
                )}
              </div>
              
              <div className="p-4">
                <h3 
                  className="font-semibold text-gray-800 mb-2 cursor-pointer hover:text-blue-600 transition-colors truncate"
                  onClick={() => onProductClick(product)}
                >
                  {product.name}
                </h3>
                
                <div className="flex items-center mb-2">
                  <div className="flex text-yellow-400">
                    {[...Array(5)].map((_, i) => (
                      <svg key={i} className={`w-4 h-4 ${i < Math.floor(product.rating) ? 'text-yellow-400' : 'text-gray-300'}`} fill="currentColor" viewBox="0 0 20 20">
                        <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                      </svg>
                    ))}
                  </div>
                  <span className="text-sm text-gray-600 ml-2">({product.reviews})</span>
                </div>
                
                <div className="flex items-center mb-3">
                  <span className="text-lg font-bold text-gray-800">₹{product.price.toLocaleString()}</span>
                  {product.originalPrice > product.price && (
                    <span className="text-sm text-gray-500 line-through ml-2">₹{product.originalPrice.toLocaleString()}</span>
                  )}
                </div>
                
                <button 
                  onClick={(e) => {
                    e.stopPropagation();
                    onAddToCart(product);
                  }}
                  className="w-full bg-orange-500 text-white py-2 rounded-lg font-semibold hover:bg-orange-600 transition-colors"
                >
                  Add to Cart
                </button>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

// Product Detail Component
export const ProductDetail = ({ product, onBack, onAddToCart }) => {
  const [selectedImage, setSelectedImage] = useState(0);
  const [quantity, setQuantity] = useState(1);
  
  // Mock additional images (using same image for demo)
  const productImages = [product.image, product.image, product.image];

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container mx-auto px-4">
        {/* Back Button */}
        <button 
          onClick={onBack}
          className="flex items-center text-blue-600 hover:text-blue-800 mb-6 transition-colors"
        >
          <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M15 19l-7-7 7-7" />
          </svg>
          Back to Products
        </button>

        <div className="bg-white rounded-lg shadow-lg overflow-hidden">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 p-8">
            {/* Product Images */}
            <div>
              <div className="mb-4">
                <img 
                  src={productImages[selectedImage]} 
                  alt={product.name}
                  className="w-full h-96 object-cover rounded-lg"
                />
              </div>
              <div className="flex space-x-2">
                {productImages.map((image, index) => (
                  <button
                    key={index}
                    onClick={() => setSelectedImage(index)}
                    className={`w-16 h-16 rounded border-2 overflow-hidden ${
                      selectedImage === index ? 'border-blue-500' : 'border-gray-300'
                    }`}
                  >
                    <img src={image} alt="" className="w-full h-full object-cover" />
                  </button>
                ))}
              </div>
            </div>

            {/* Product Info */}
            <div>
              <h1 className="text-3xl font-bold text-gray-800 mb-4">{product.name}</h1>
              
              <div className="flex items-center mb-4">
                <div className="flex text-yellow-400 mr-2">
                  {[...Array(5)].map((_, i) => (
                    <svg key={i} className={`w-5 h-5 ${i < Math.floor(product.rating) ? 'text-yellow-400' : 'text-gray-300'}`} fill="currentColor" viewBox="0 0 20 20">
                      <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                    </svg>
                  ))}
                </div>
                <span className="text-gray-600">({product.reviews} reviews)</span>
              </div>

              <div className="mb-6">
                <div className="flex items-center mb-2">
                  <span className="text-3xl font-bold text-gray-800">₹{product.price.toLocaleString()}</span>
                  {product.originalPrice > product.price && (
                    <>
                      <span className="text-xl text-gray-500 line-through ml-3">₹{product.originalPrice.toLocaleString()}</span>
                      <span className="bg-green-100 text-green-800 px-2 py-1 text-sm font-semibold rounded ml-3">
                        {product.discount}% off
                      </span>
                    </>
                  )}
                </div>
                <p className="text-green-600 font-semibold">Free delivery</p>
              </div>

              <div className="mb-6">
                <h3 className="font-semibold text-gray-800 mb-2">Description</h3>
                <p className="text-gray-600">{product.description}</p>
              </div>

              <div className="mb-6">
                <h3 className="font-semibold text-gray-800 mb-2">Key Features</h3>
                <ul className="space-y-1">
                  {product.features.map((feature, index) => (
                    <li key={index} className="flex items-center text-gray-600">
                      <svg className="w-4 h-4 text-green-500 mr-2" fill="currentColor" viewBox="0 0 20 20">
                        <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                      </svg>
                      {feature}
                    </li>
                  ))}
                </ul>
              </div>

              <div className="flex items-center space-x-4 mb-6">
                <div className="flex items-center border rounded">
                  <button 
                    onClick={() => setQuantity(Math.max(1, quantity - 1))}
                    className="px-3 py-2 hover:bg-gray-100"
                  >
                    -
                  </button>
                  <span className="px-4 py-2 border-x">{quantity}</span>
                  <button 
                    onClick={() => setQuantity(quantity + 1)}
                    className="px-3 py-2 hover:bg-gray-100"
                  >
                    +
                  </button>
                </div>
              </div>

              <div className="flex space-x-4">
                <button 
                  onClick={() => {
                    for (let i = 0; i < quantity; i++) {
                      onAddToCart(product);
                    }
                  }}
                  className="flex-1 bg-orange-500 text-white py-3 rounded-lg font-semibold hover:bg-orange-600 transition-colors"
                >
                  Add to Cart
                </button>
                <button className="flex-1 bg-blue-600 text-white py-3 rounded-lg font-semibold hover:bg-blue-700 transition-colors">
                  Buy Now
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

// Cart Sidebar Component
export const CartSidebar = ({ isOpen, onClose, items, onRemove, onUpdateQuantity }) => {
  const total = items.reduce((sum, item) => sum + (item.price * item.quantity), 0);

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 z-50">
      <div className="fixed right-0 top-0 h-full w-96 bg-white shadow-xl">
        <div className="p-6 border-b">
          <div className="flex items-center justify-between">
            <h2 className="text-xl font-bold">Shopping Cart</h2>
            <button 
              onClick={onClose}
              className="text-gray-500 hover:text-gray-700"
            >
              <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
          </div>
        </div>

        <div className="flex-1 overflow-y-auto p-6">
          {items.length === 0 ? (
            <div className="text-center text-gray-500 py-8">
              <svg className="w-16 h-16 mx-auto mb-4 text-gray-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4m2.6 8L6 9H3m4 4v6a1 1 0 001 1h8a1 1 0 001-1v-6M9 17h6" />
              </svg>
              <p>Your cart is empty</p>
            </div>
          ) : (
            <div className="space-y-4">
              {items.map((item) => (
                <div key={item.id} className="flex items-center space-x-4 border-b pb-4">
                  <img 
                    src={item.image} 
                    alt={item.name}
                    className="w-16 h-16 object-cover rounded"
                  />
                  <div className="flex-1">
                    <h3 className="font-semibold text-sm">{item.name}</h3>
                    <p className="text-gray-600 text-sm">₹{item.price.toLocaleString()}</p>
                    <div className="flex items-center space-x-2 mt-2">
                      <button 
                        onClick={() => onUpdateQuantity(item.id, item.quantity - 1)}
                        className="px-2 py-1 bg-gray-200 rounded text-xs"
                      >
                        -
                      </button>
                      <span className="text-sm">{item.quantity}</span>
                      <button 
                        onClick={() => onUpdateQuantity(item.id, item.quantity + 1)}
                        className="px-2 py-1 bg-gray-200 rounded text-xs"
                      >
                        +
                      </button>
                      <button 
                        onClick={() => onRemove(item.id)}
                        className="text-red-500 text-xs ml-2"
                      >
                        Remove
                      </button>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {items.length > 0 && (
          <div className="border-t p-6">
            <div className="flex justify-between items-center mb-4">
              <span className="font-bold">Total: ₹{total.toLocaleString()}</span>
            </div>
            <button className="w-full bg-orange-500 text-white py-3 rounded-lg font-semibold hover:bg-orange-600 transition-colors">
              Proceed to Checkout
            </button>
          </div>
        )}
      </div>
    </div>
  );
};

// Footer Component
export const Footer = () => {
  return (
    <footer className="bg-gray-800 text-white py-12">
      <div className="container mx-auto px-4">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
          <div>
            <h3 className="font-bold text-lg mb-4">ABOUT</h3>
            <ul className="space-y-2 text-sm text-gray-300">
              <li><a href="#" className="hover:text-white transition-colors">Contact Us</a></li>
              <li><a href="#" className="hover:text-white transition-colors">About Us</a></li>
              <li><a href="#" className="hover:text-white transition-colors">Careers</a></li>
              <li><a href="#" className="hover:text-white transition-colors">Flipkart Stories</a></li>
              <li><a href="#" className="hover:text-white transition-colors">Press</a></li>
            </ul>
          </div>
          
          <div>
            <h3 className="font-bold text-lg mb-4">HELP</h3>
            <ul className="space-y-2 text-sm text-gray-300">
              <li><a href="#" className="hover:text-white transition-colors">Payments</a></li>
              <li><a href="#" className="hover:text-white transition-colors">Shipping</a></li>
              <li><a href="#" className="hover:text-white transition-colors">Cancellation & Returns</a></li>
              <li><a href="#" className="hover:text-white transition-colors">FAQ</a></li>
            </ul>
          </div>
          
          <div>
            <h3 className="font-bold text-lg mb-4">POLICY</h3>
            <ul className="space-y-2 text-sm text-gray-300">
              <li><a href="#" className="hover:text-white transition-colors">Return Policy</a></li>
              <li><a href="#" className="hover:text-white transition-colors">Terms of Use</a></li>
              <li><a href="#" className="hover:text-white transition-colors">Security</a></li>
              <li><a href="#" className="hover:text-white transition-colors">Privacy</a></li>
            </ul>
          </div>
          
          <div>
            <h3 className="font-bold text-lg mb-4">SOCIAL</h3>
            <ul className="space-y-2 text-sm text-gray-300">
              <li><a href="#" className="hover:text-white transition-colors">Facebook</a></li>
              <li><a href="#" className="hover:text-white transition-colors">Twitter</a></li>
              <li><a href="#" className="hover:text-white transition-colors">YouTube</a></li>
            </ul>
          </div>
        </div>
        
        <div className="border-t border-gray-700 mt-8 pt-8 text-center text-sm text-gray-400">
          <p>&copy; 2007-2025 Flipkart.com</p>
        </div>
      </div>
    </footer>
  );
};