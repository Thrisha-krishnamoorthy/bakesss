import { useState, useEffect } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import { Minus, Plus, ShoppingBag, ArrowLeft } from 'lucide-react';
import { useCart } from '../context/CartContext';
import { useToast } from '../hooks/use-toast';
import Navbar from '../components/Navbar';
import Footer from '../components/Footer';
import ProductCard from '../components/ProductCard';
import { useQuery } from '@tanstack/react-query';
import { fetchProducts } from '../utils/api';
import { formatCurrency } from '../utils/formatters';

const ProductDetail = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [quantity, setQuantity] = useState(1);
  const [isImageLoaded, setIsImageLoaded] = useState(false);
  const [selectedSize, setSelectedSize] = useState<string>('');
  const [currentPrice, setCurrentPrice] = useState<number>(0);
  const { addToCart } = useCart();
  const { toast } = useToast();
  
  const { data: products = [], isLoading: isProductsLoading } = useQuery({
    queryKey: ['products'],
    queryFn: fetchProducts
  });
  
  const product = products.find(p => p.id === id);
  
  const relatedProducts = products
    .filter(p => product && p.category === product.category && p.id !== product.id)
    .slice(0, 3);
  
  useEffect(() => {
    window.scrollTo(0, 0);
    setQuantity(1);
    
    // Initialize size options if product has them
    if (product?.sizeOptions && product.sizeOptions.length > 0) {
      setSelectedSize(product.sizeOptions[0].size);
      setCurrentPrice(product.sizeOptions[0].price);
    } else {
      setSelectedSize('');
      setCurrentPrice(product?.price || 0);
    }
  }, [id, product]);
  
  if (isProductsLoading) {
    return (
      <>
        <Navbar />
        <div className="page-container py-16 mt-16">
          <div className="grid md:grid-cols-2 gap-8 lg:gap-12">
            <div className="bg-muted animate-pulse rounded-lg aspect-square" />
            <div className="space-y-4">
              <div className="bg-muted animate-pulse h-8 w-2/3 rounded" />
              <div className="bg-muted animate-pulse h-6 w-1/4 rounded" />
              <div className="bg-muted animate-pulse h-24 w-full rounded mt-6" />
              <div className="bg-muted animate-pulse h-10 w-full rounded mt-8" />
            </div>
          </div>
        </div>
        <Footer />
      </>
    );
  }
  
  if (!product) {
    return (
      <>
        <Navbar />
        <div className="page-container text-center py-16 mt-16">
          <h1 className="text-2xl font-medium mb-4">Product Not Found</h1>
          <p className="text-muted-foreground mb-6">Sorry, the product you're looking for doesn't exist.</p>
          <button
            onClick={() => navigate('/shop')}
            className="inline-flex items-center text-primary hover:text-primary/80 transition-colors"
          >
            <ArrowLeft className="mr-2 h-4 w-4" /> Back to Shop
          </button>
        </div>
        <Footer />
      </>
    );
  }
  
  const handleQuantityChange = (newQuantity: number) => {
    const isPastry = product?.category?.toLowerCase() === 'Pillaiyar';
    if (newQuantity < (isPastry ? 0.25 : 1)) return;
    setQuantity(newQuantity);
  };
  
  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const value = parseFloat(e.target.value);
    if (!isNaN(value)) {
      // Only allow decimal values for Pillaiyar
      if (product?.category?.toLowerCase() !== 'Pillaiyar' && !Number.isInteger(value)) {
        toast({
          title: "Invalid quantity",
          description: "Please enter a whole number quantity for this product",
          variant: "destructive"
        });
        return;
      }
      
      // Ensure minimum quantity
      const isPastry = product?.category?.toLowerCase() === 'Pillaiyar';
      if (value < (isPastry ? 0.25 : 1)) return;
      
      setQuantity(value);
    }
  };
  
  const handleSizeChange = (size: string) => {
    setSelectedSize(size);
    const sizeOption = product?.sizeOptions?.find(opt => opt.size === size);
    if (sizeOption) {
      setCurrentPrice(sizeOption.price);
    }
  };

  const handleAddToCart = () => {
    // Check if size is required but not selected
    if (product?.sizeOptions && product.sizeOptions.length > 0 && !selectedSize) {
      toast({
        title: "Size required",
        description: "Please select a size before adding to cart",
        variant: "destructive"
      });
      return;
    }
    
    // Validate quantity before adding to cart
    if (product?.category?.toLowerCase() !== 'Pillaiyar' && !Number.isInteger(quantity)) {
      toast({
        title: "Invalid quantity",
        description: "Please enter a whole number quantity for this product",
        variant: "destructive"
      });
      return;
    }
    
    // Ensure minimum quantity based on category
    const isPastry = product?.category?.toLowerCase() === 'Pillaiyar';
    const minQuantity = isPastry ? 0.25 : 1;
    
    if (quantity < minQuantity) {
      toast({
        title: "Invalid quantity",
        description: isPastry 
          ? "Minimum quantity is 0.25 for Pillaiyar" 
          : "Minimum quantity is 1",
        variant: "destructive"
      });
      return;
    }
    
    addToCart(product, quantity, selectedSize, currentPrice);
    toast({
      title: "Added to cart",
      description: `${quantity} × ${product.name}${selectedSize ? ` (${selectedSize})` : ''} has been added to your cart.`,
    });
  };

  const fallbackImage = "https://images.unsplash.com/photo-1495147466023-ac5c588e2e94?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2787&q=80";

  return (
    <>
      <Navbar />
      <main className="page-container pt-24">
        <button
          onClick={() => navigate('/')}
          className="inline-flex items-center text-muted-foreground hover:text-primary transition-colors mb-6"
        >
          <ArrowLeft className="mr-2 h-4 w-4" /> Back to Home
        </button>
        
        <div className="grid md:grid-cols-2 gap-8 lg:gap-12">
          <div className="relative bg-muted rounded-lg overflow-hidden">
            {!isImageLoaded && (
              <div className="absolute inset-0 bg-muted animate-pulse" />
            )}
            <img
              src={product.image}
              alt={product.name}
              className={`w-full h-full object-cover aspect-square ${
                isImageLoaded ? 'opacity-100' : 'opacity-0'
              }`}
              onLoad={() => setIsImageLoaded(true)}
              onError={(e) => {
                const imgElement = e.target as HTMLImageElement;
                imgElement.src = fallbackImage;
                setIsImageLoaded(true);
              }}
            />
          </div>
          
          <div className="flex flex-col">
            <h1 className="text-3xl font-serif">{product.name}</h1>
            <p className="text-2xl font-semibold mt-2">{formatCurrency(currentPrice || product.price)}</p>
            
            <div className="mt-6">
              <p className="text-muted-foreground">{product.longDescription || product.description}</p>
            </div>
            
            <div className="mt-4">
              <h3 className="text-sm font-medium text-muted-foreground mb-2">Category</h3>
              <p className="text-sm">{product.category}</p>
            </div>
            
            <div className="mt-4">
              <h3 className="text-sm font-medium text-muted-foreground mb-2">Availability</h3>
              <p className={`text-sm ${product.inStock ? 'text-green-600' : 'text-red-600'}`}>
                {product.inStock ? 'In Stock' : 'Out of Stock'}
              </p>
            </div>
            
            <div className="mt-8 space-y-4">
              {product.sizeOptions && product.sizeOptions.length > 0 && (
                <div>
                  <h3 className="text-sm font-medium text-muted-foreground mb-2">Size</h3>
                  <select
                    value={selectedSize}
                    onChange={(e) => handleSizeChange(e.target.value)}
                    className="w-full px-4 py-2 border border-input rounded-md bg-background text-foreground focus:outline-none focus:ring-2 focus:ring-primary"
                  >
                    {product.sizeOptions.map((option) => (
                      <option key={option.size} value={option.size}>
                        {option.size} - {formatCurrency(option.price)}
                      </option>
                    ))}
                  </select>
                </div>
              )}
              
              <div>
                <h3 className="text-sm font-medium text-muted-foreground mb-2">Quantity</h3>
                <div className="flex items-center border border-input rounded-md w-fit">
                  <button
                    onClick={() => {
                      const isPastry = product?.category?.toLowerCase() === 'Pillaiyar';
                      handleQuantityChange(
                        isPastry 
                          ? Math.round((quantity - 0.25) * 100) / 100 
                          : quantity - 1
                      );
                    }}
                    className="p-2 hover:bg-muted transition-colors"
                    aria-label="Decrease quantity"
                    disabled={quantity <= (product?.category?.toLowerCase() === 'Pillaiyar' ? 0.25 : 1)}
                  >
                    <Minus className="h-4 w-4" />
                  </button>
                  <input
                    type="number"
                    min={product?.category?.toLowerCase() === 'Pillaiyar' ? "0.25" : "1"}
                    step={product?.category?.toLowerCase() === 'Pillaiyar' ? "0.25" : "1"}
                    value={quantity}
                    onChange={handleInputChange}
                    className="w-20 text-center text-sm font-medium py-2 border-0 focus:ring-0"
                    aria-label="Quantity"
                  />
                  <button
                    onClick={() => {
                      const isPastry = product?.category?.toLowerCase() === 'Pillaiyar';
                      handleQuantityChange(
                        isPastry 
                          ? Math.round((quantity + 0.25) * 100) / 100 
                          : quantity + 1
                      );
                    }}
                    className="p-2 hover:bg-muted transition-colors"
                    aria-label="Increase quantity"
                  >
                    <Plus className="h-4 w-4" />
                  </button>
                </div>
                {/* {product?.category?.toLowerCase() !== 'Pillaiyar' && (
                  <p className="text-xs text-muted-foreground mt-1">
                    Only whole numbers allowed for this product
                  </p>
                )} */}
                {/* {product?.category?.toLowerCase() === 'Pillaiyar' && (
                  <p className="text-xs text-muted-foreground mt-1">
                    
                  </p>
                )} */}
              </div>
              
              <button
                onClick={handleAddToCart}
                className="w-full bg-primary text-primary-foreground px-6 py-3 rounded-md font-medium flex items-center justify-center transition-all hover:bg-primary/90 btn-hover"
                disabled={!product.inStock}
              >
                <ShoppingBag className="mr-2 h-5 w-5" /> 
                {product.inStock ? 'Add to Cart' : 'Out of Stock'}
              </button>
              
              <Link to="/cart" className="w-full bg-secondary text-secondary-foreground px-6 py-3 rounded-md font-medium flex items-center justify-center transition-all hover:bg-secondary/90 btn-hover mt-4">
                View Cart
              </Link>
            </div>
          </div>
        </div>
        
        {relatedProducts.length > 0 && (
          <section className="mt-16">
            <h2 className="section-title">You Might Also Like</h2>
            <div className="product-grid">
              {relatedProducts.map(product => (
                <ProductCard key={product.id} product={product} />
              ))}
            </div>
          </section>
        )}
      </main>
      <Footer />
    </>
  );
};

export default ProductDetail;
