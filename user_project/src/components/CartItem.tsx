import { useState } from 'react';
import { Link } from 'react-router-dom';
import { Minus, Plus, Trash2 } from 'lucide-react';
import { CartItem as CartItemType } from '../utils/types';
import { useCart } from '../context/CartContext';
import { formatCurrency } from '../utils/formatters';
import { Button } from './ui/button';

interface CartItemProps {
  item: CartItemType;
}

const CartItem = ({ item }: CartItemProps) => {
  const [isImageLoaded, setIsImageLoaded] = useState(false);
  const { updateQuantity, removeFromCart } = useCart();
  // Calculate item total with proper decimal handling
  // Use selectedPrice if available, otherwise use product price
  const price = item.selectedPrice || item.product.price;
  const itemTotal = Math.round(price * item.quantity * 100) / 100;

  return (
    <div className="flex items-start py-6 first:pt-0 border-b border-border last:border-b-0 animate-fade-in">
      {/* Product image */}
      <div className="relative h-24 w-24 rounded-md overflow-hidden bg-muted mr-4">
        {!isImageLoaded && (
          <div className="absolute inset-0 bg-muted animate-pulse" />
        )}
        <img
          src={item.product.image}
          alt={item.product.name}
          className={`object-cover h-full w-full ${isImageLoaded ? 'opacity-100' : 'opacity-0'}`}
          onLoad={() => setIsImageLoaded(true)}
        />
      </div>

      {/* Product details */}
      <div className="flex-1 min-w-0">
        <Link 
          to={`/product/${item.product.id}`}
          className="font-medium text-primary hover:text-primary/80 transition-colors"
        >
          {item.product.name}
        </Link>
        {item.selectedSize && (
          <p className="text-sm text-muted-foreground mt-1">Size: {item.selectedSize}</p>
        )}
        <p className="text-sm text-muted-foreground mt-1">{item.product.description}</p>
        
        {/* Quantity controls */}
        <div className="flex items-center gap-2 mt-4">
          <div className="flex items-center border border-input rounded-md">
            <Button
              variant="ghost"
              size="icon"
              onClick={() => updateQuantity(item.product.id, Math.max(1, item.quantity - 1))}
              className="h-8 w-8"
            >
              <Minus className="h-3 w-3" />
            </Button>
            <div className="relative">
              <input
                type="number"
                value={item.quantity}
                onChange={(e) => {
                  const value = parseInt(e.target.value);
                  if (!isNaN(value) && value > 0) {
                    updateQuantity(item.product.id, value);
                  }
                }}
                className="w-16 text-center text-sm font-medium py-1 border-0 focus:ring-0"
                aria-label="Quantity"
              />
            </div>
            <Button
              variant="ghost"
              size="icon"
              onClick={() => updateQuantity(item.product.id, item.quantity + 1)}
              className="h-8 w-8"
            >
              <Plus className="h-3 w-3" />
            </Button>
          </div>
        </div>

        {/* Price and remove */}
        <div className="flex items-center space-x-4 mt-4">
          <div className="flex flex-col">
            <span className="font-medium">{formatCurrency(itemTotal)}</span>
          </div>
          <Button
            variant="ghost"
            size="icon"
            onClick={() => removeFromCart(item.product.id)}
            className="text-muted-foreground hover:text-destructive"
          >
            <Trash2 className="h-4 w-4" />
          </Button>
        </div>
      </div>
    </div>
  );
};

export default CartItem;
