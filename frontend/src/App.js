import React, { useState } from 'react';
import './App.css';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { 
  Header, 
  Navigation, 
  HeroBanner, 
  CategorySection, 
  DealsSection, 
  ProductGrid, 
  Footer,
  ProductDetail,
  CartSidebar 
} from './components';

function App() {
  const [currentPage, setCurrentPage] = useState('home');
  const [selectedProduct, setSelectedProduct] = useState(null);
  const [cartItems, setCartItems] = useState([]);
  const [isCartOpen, setIsCartOpen] = useState(false);

  const addToCart = (product) => {
    const existingItem = cartItems.find(item => item.id === product.id);
    if (existingItem) {
      setCartItems(cartItems.map(item => 
        item.id === product.id 
          ? { ...item, quantity: item.quantity + 1 }
          : item
      ));
    } else {
      setCartItems([...cartItems, { ...product, quantity: 1 }]);
    }
    setIsCartOpen(true);
  };

  const removeFromCart = (productId) => {
    setCartItems(cartItems.filter(item => item.id !== productId));
  };

  const updateQuantity = (productId, quantity) => {
    if (quantity === 0) {
      removeFromCart(productId);
      return;
    }
    setCartItems(cartItems.map(item => 
      item.id === productId ? { ...item, quantity } : item
    ));
  };

  if (currentPage === 'product' && selectedProduct) {
    return (
      <div className="App">
        <BrowserRouter>
          <Header 
            cartItems={cartItems} 
            setIsCartOpen={setIsCartOpen}
            setCurrentPage={setCurrentPage}
          />
          <ProductDetail 
            product={selectedProduct} 
            onBack={() => setCurrentPage('home')}
            onAddToCart={addToCart}
          />
          <Footer />
          <CartSidebar 
            isOpen={isCartOpen}
            onClose={() => setIsCartOpen(false)}
            items={cartItems}
            onRemove={removeFromCart}
            onUpdateQuantity={updateQuantity}
          />
        </BrowserRouter>
      </div>
    );
  }

  return (
    <div className="App">
      <BrowserRouter>
        <Header 
          cartItems={cartItems} 
          setIsCartOpen={setIsCartOpen}
          setCurrentPage={setCurrentPage}
        />
        <Navigation />
        <main>
          <HeroBanner />
          <CategorySection />
          <DealsSection />
          <ProductGrid 
            onProductClick={(product) => {
              setSelectedProduct(product);
              setCurrentPage('product');
            }}
            onAddToCart={addToCart}
          />
        </main>
        <Footer />
        <CartSidebar 
          isOpen={isCartOpen}
          onClose={() => setIsCartOpen(false)}
          items={cartItems}
          onRemove={removeFromCart}
          onUpdateQuantity={updateQuantity}
        />
      </BrowserRouter>
    </div>
  );
}

export default App;