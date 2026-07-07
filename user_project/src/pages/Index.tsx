import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { ChevronRight, ArrowRight, UserPlus } from 'lucide-react';
import { categories } from '../utils/data';
import ProductCard from '../components/ProductCard';
import Navbar from '../components/Navbar';
import Footer from '../components/Footer';
import { useAuth } from '../context/AuthContext';
import { useQuery } from '@tanstack/react-query';
import { Product } from '../utils/types';
import { fetchProducts } from '../utils/api';

const Index = () => {
  const [isHeroLoaded, setIsHeroLoaded] = useState(false);
  const [heroImageUrl] = useState('/home_design.png');
  const [isBakerImageLoaded, setIsBakerImageLoaded] = useState(false);
  const [showFlowers, setShowFlowers] = useState(true);
  const { isAuthenticated } = useAuth();
  
  const { data: allProducts = [], isLoading } = useQuery({
    queryKey: ['products'],
    queryFn: fetchProducts
  });
  
  // Get random products for featured section (showing 3 products)
  const getRandomProducts = (products: Product[], count: number) => {
    if (products.length <= count) return products;
    
    const shuffled = [...products].sort(() => 0.5 - Math.random());
    return shuffled.slice(0, count);
  };
  
  // Always ensure we have exactly 3 featured products
  let featuredProducts = getRandomProducts(allProducts, 3);
  
  // If we don't have enough products, create placeholder products to fill the grid
  if (featuredProducts.length < 3) {
    const placeholderProducts: Product[] = [
      {
        id: 'placeholder-1',
        name: 'Chocolate Chip Cookies',
        description: 'Classic chocolate chip cookies made with premium chocolate',
        price: 12.99,
        category: 'Cookies',
        image: 'https://images.unsplash.com/photo-1499636136210-6f4ee915583e',
        featured: true,
        inStock: true,
        quantity: 20
      },
      {
        id: 'placeholder-2',
        name: 'Artisan Sourdough Bread',
        description: 'Traditional sourdough bread with a crispy crust',
        price: 8.99,
        category: 'Breads',
        image: 'https://images.unsplash.com/photo-1585478259715-1c195a3c7fbc',
        featured: true,
        inStock: true,
        quantity: 15
      },
      {
        id: 'placeholder-3',
        name: 'Blueberry Muffins',
        description: 'Fluffy muffins packed with fresh blueberries',
        price: 9.99,
        category: 'Pillaiyar',
        image: 'https://images.unsplash.com/photo-1607958996333-41aef7caefaa',
        featured: true,
        inStock: true,
        quantity: 25
      }
    ];
    
    // Add only as many placeholder products as needed to reach 3 total
    const neededPlaceholders = 3 - featuredProducts.length;
    featuredProducts = [...featuredProducts, ...placeholderProducts.slice(0, neededPlaceholders)];
  }
  
  useEffect(() => {
    // Preload hero image
    const img = new Image();
    img.src = heroImageUrl;
    img.onload = () => setIsHeroLoaded(true);

    // Preload baker image
    const bakerImg = new Image();
    bakerImg.src = "https://images.unsplash.com/photo-1591247378419-2c8a71f593f9?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2680&q=80";
    bakerImg.onload = () => setIsBakerImageLoaded(true);
  }, [heroImageUrl]);

  // Get random 5 categories from the categories array (excluding 'all')
  const getRandomCategories = (count: number) => {
    const categoriesWithoutAll = categories.filter(cat => cat.id !== 'all');
    const shuffled = [...categoriesWithoutAll].sort(() => 0.5 - Math.random());
    return shuffled.slice(0, count);
  };

  const randomCategories = getRandomCategories(5);

  // Get a random product image for each category
  const getRandomImageForCategory = (categoryId: string) => {
    const productsInCategory = allProducts.filter(product => product.category === categoryId);
    if (productsInCategory.length > 0) {
      const randomProduct = productsInCategory[Math.floor(Math.random() * productsInCategory.length)];
      return randomProduct.image;
    }
    // Fallback image if no products in category
    return 'https://images.unsplash.com/photo-1517433670267-08bbd4be890f?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2796&q=80';
  };

  // Create category data for display with random images from products
  const categoryDisplayData = randomCategories.map(cat => ({
    id: cat.id,
    name: cat.name,
    image: getRandomImageForCategory(cat.id)
  }));

  return (
    <>
      <Navbar />
      <main>
        {/* Hero section */}
        <section 
          className="relative h-screen min-h-[800px] flex items-center justify-center overflow-hidden w-full"
          aria-label="Hero banner"
        >
          <div 
            className={`absolute inset-0 transition-opacity duration-1000 ${isHeroLoaded ? 'opacity-100' : 'opacity-0'}`}
            style={{
              backgroundImage: `url(${heroImageUrl})`,
              backgroundSize: 'cover',
              backgroundPosition: 'center'
            }}
          />

          {/* Flower Rain Effect - Only on home page */}
{showFlowers && (
  <div className="absolute inset-0 pointer-events-none overflow-hidden">
    {Array.from({ length: 15 }).map((_, i) => (
      <img
        key={i}
        src="/images/pink-flower-removebg-preview.png"
        alt="Flower"
        className="absolute w-6 h-6 opacity-80"
        style={{
          left: `${Math.random() * 100}%`,
          animation: `flowerFall ${3 + Math.random() * 2}s linear infinite`,
          animationDelay: `${Math.random() * 3}s`,
        }}
      />
    ))}
  </div>
)}

<style>{`
  @keyframes flowerFall {
    0% {
      transform: translateY(-100px);
      opacity: 0;
    }
    10% {
      opacity: 0.8;
    }
    90% {
      opacity: 0.8;
    }
    100% {
      transform: translateY(calc(100vh + 100px));
      opacity: 0;
    }
  }
`}</style>


          <div className="relative z-10 text-center px-6 sm:px-8 lg:px-12 max-w-6xl mx-auto">
            
            <h1 style={{ color: 'white' }}>.                                    </h1>
                        <h1 style={{ color: 'white' }}>.                                    </h1>
            <h1 style={{ color: 'white' }}>.                                    </h1>
            <h1 style={{ color: 'white' }}>.                                    </h1>
            <h1 style={{ color: 'white' }}>.                                    </h1>
            <h1 style={{ color: 'white' }}>.                                    </h1>
            <h1 style={{ color: 'white' }}>.                                    </h1>
            <h1 style={{ color: 'white' }}>.                                    </h1>
            <h1 style={{ color: 'white' }}>.                                    </h1>
            <h1 style={{ color: 'white' }}>.                                    </h1>
            <h1 style={{ color: 'white' }}>.                                    </h1>
            <h1 style={{ color: 'white' }}>.                                    </h1>
            <h1 style={{ color: 'white' }}>.                                    </h1>
            <h1 style={{ color: 'white' }}>.                                    </h1>

            <h1 className="text-6xl md:text-7xl lg:text-8xl font-serif font-light text-pink-500 bg-white md:bg-transparent mb-10 animate-fade-in px-4 py-2 md:px-0 md:py-0 rounded-lg md:rounded-none">
              Welcome God to Your Home
            </h1>
            <p className="text-2xl md:text-3xl text-black/90 mb-12 max-w-4xl mx-auto animate-fade-in">
            100% Handmade Tanjore Painting Lets Embrace the Originality, 100% Pure Gold Leaf ,100 % Garunteed Quality
          
            </p>
            <div className="flex flex-col sm:flex-row items-center justify-center gap-8 animate-fade-in">
              <Link 
                to="/shop" 
                className="bg-primary text-primary-foreground px-10 py-6 rounded-xl font-medium transition-all hover:bg-primary/90 btn-hover flex items-center text-2xl"
              >
                Shop Now <ArrowRight className="ml-3 h-6 w-6" />
              </Link>
              {!isAuthenticated && (
                <Link
                  to="/register"
                  className="bg-white/20 backdrop-blur-sm text-white px-10 py-6 rounded-xl font-medium transition-all hover:bg-white/30 btn-hover flex items-center text-2xl"
                >
                  Create Account <UserPlus className="ml-3 h-6 w-6" />
                </Link>
              )}
              {isAuthenticated ? (
                <Link
                  to="/about"
                  className="bg-white/20 backdrop-blur-sm text-black px-10 py-6 rounded-xl font-medium transition-all hover:bg-white/30 btn-hover text-2xl"
                >
                  Our Story
                </Link>
              ) : null}
            </div>
          </div>
        </section>

        {/* Featured products section */}
        <section className="page-container py-20">
          <div className="content-container">
            <div className="flex items-center justify-between mb-12">
              <h2 className="text-5xl font-serif font-light text-primary">Featured Paintings</h2>
              <Link 
                to="/shop" 
                className="text-xl font-medium text-primary flex items-center hover:underline"
              >
                View all <ChevronRight className="h-5 w-5 ml-2" />
              </Link>
            </div>
            
            <div className="featured-products-grid gap-8 xl:gap-10">
              {isLoading ? (
                // Show loading placeholders
                Array(3).fill(0).map((_, index) => (
                  <div key={index} className="bg-muted animate-pulse rounded-lg p-4 h-64" />
                ))
              ) : featuredProducts.length > 0 ? (
                featuredProducts.slice(0, 3).map(product => (
                  <ProductCard key={product.id} product={product} hidePrice />
                ))
              ) : (
                <div className="col-span-full text-center py-8">
                  <p className="text-muted-foreground">No products available right now.</p>
                </div>
              )}
            </div>
          </div>
        </section>

        {/* Categories section */}
        <section className="page-container">
          <div className="content-container">
            <h2 className="section-title">Categorical Subjects</h2>
            <div className="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-5 gap-6">
              {categoryDisplayData.map((category) => (
                <Link
                  key={category.id}
                  to={`/shop?category=${encodeURIComponent(category.id)}`}
                  className="relative overflow-hidden rounded-lg aspect-[4/3] group hover:shadow-lg transition-all"
                >
                  <div 
                    className="absolute inset-0 bg-black opacity-40 group-hover:opacity-30 transition-opacity" 
                  />
                  <div 
                    className="absolute inset-0 bg-cover bg-center transform transition-transform duration-700 group-hover:scale-110"
                    style={{ backgroundImage: `url(${category.image})` }}
                  />
                  <div className="absolute inset-0 flex items-center justify-center p-4">
                    <h3 className="text-white text-2xl font-medium text-center">
                      {category.name}
                    </h3>
                  </div>
                </Link>
              ))}
            </div>
          </div>
        </section>

        {/* About section */}
        <section className="py-16 px-4 sm:px-6 lg:px-8 bg-accent mt-16">
          <div className="content-container">
            <div className="grid md:grid-cols-2 gap-12 items-center">
              <div>
                <span className="text-sm font-medium text-muted-foreground block mb-2">Our Approach</span>
                <h2 className="section-title">Crafted with Passion</h2>
                <p className="text-muted-foreground mb-6"style={{color:'black',fontSize:'20px'}}>
                  At KJTS Paintings, we celebrate the timeless grandeur of Tanjore art — a tradition that blends devotion, artistry, and heritage.

Each painting is handcrafted with divine precision, following ancient techniques passed down through generations. We use only the finest natural pigments, pure gold foil, and traditional materials sourced from skilled local artisans to preserve the authenticity and radiance of every masterpiece.

Our master artists infuse every brushstroke with decades of experience and heartfelt devotion, ensuring that each Tanjore painting embodies spiritual grace, royal elegance, and vibrant cultural beauty.

At KJTS Paintings, we believe that every creation is not just a painting — it’s a living reflection of South India’s sacred legacy, bringing prosperity, peace, and divine energy to your home.
                </p>
                <p className="text-muted-foreground mb-6">
                  Our master bakers bring decades of experience to their craft, ensuring that every item that leaves our bakery meets our exacting standards of quality and taste.
                </p>
                <Link 
                  to="/about"
                  className="text-primary inline-flex items-center font-medium hover:underline"
                >
                  Learn more about our story <ChevronRight className="ml-1 h-4 w-4" />
                </Link>
              </div>
              <div className="relative rounded-lg overflow-hidden aspect-square">
                {!isBakerImageLoaded && (
                  <div className="absolute inset-0 bg-muted animate-pulse" />
                )}
                <img 
                  src="/th (7).jpeg" 
                  alt="Baker working with dough" 
                  style={{width:'100%',height:'70%'}}
                  className={`object-cover w-full h-full ${isBakerImageLoaded ? 'opacity-100' : 'opacity-0'}`}
                  onLoad={() => setIsBakerImageLoaded(true)}
                  onError={() => {
                    console.error("Failed to load baker image, trying fallback");
                    // If the original image fails, try a fallback
                    const img = document.createElement('img');
                    img.src = "about.jpg";
                    img.onload = () => {
                      const imgElement = document.querySelector('[alt="Baker working with dough"]') as HTMLImageElement;
                      if (imgElement) {
                        imgElement.src = img.src;
                        setIsBakerImageLoaded(true);
                      }
                    };
                  }}
                />
              </div>
            </div>
          </div>
        </section>

        {/* Testimonials section */}
        {/* <section className="page-container">
          <h2 className="section-title text-center">What Our Customers Say</h2>
          <div className="grid gap-8 md:grid-cols-3 mt-8">
            {[
              {
                name: "Sarah Johnson",
                quote: "The sourdough bread is absolutely incredible. It's better than any bakery in town!",
                image: "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2670&q=80"
              },
              {
                name: "Michael Chen",
                quote: "Their croissants are the highlight of my weekends. Perfectly flaky and buttery.",
                image: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2787&q=80"
              },
              {
                name: "Emily Rodriguez",
                quote: "I ordered a custom cake for my daughter's birthday and it was both beautiful and delicious!",
                image: "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2788&q=80"
              }
            ].map((testimonial, index) => (
              <div 
                key={index} 
                className="bg-white p-8 rounded-lg border border-border flex flex-col items-center text-center animate-fade-in"
                style={{ animationDelay: `${index * 100}ms` }}
              >
                <div className="w-16 h-16 rounded-full overflow-hidden mb-4">
                  <img 
                    src={testimonial.image} 
                    alt={testimonial.name} 
                    className="object-cover w-full h-full"
                  />
                </div>
                <p className="text-muted-foreground italic mb-4">{testimonial.quote}</p>
                <p className="font-medium">{testimonial.name}</p>
              </div>
            ))}
          </div>
        </section> */}
      </main>
      <Footer />
    </>
  );
};

export default Index;
