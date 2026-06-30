import React from 'react';
import { Link } from 'react-router-dom';

interface BrandLogoProps {
  className?: string;
}

const BrandLogo: React.FC<BrandLogoProps> = ({ className = "" }) => {
  return (
    <Link 
      to="/" 
      className={`flex items-center gap-4 transition-all hover:opacity-90 ${className}`}
    >
      <div className="flex items-center justify-center bg-transparent sm:bg-gradient-to-br sm:from-primary/90 sm:to-primary p-2 sm:p-4 rounded-full">
        <img
          src="/images/logo1.png"
          alt="KJTS Tanjore Paintings Logo"
          className="w-8 h-8 sm:w-12 sm:h-12 object-contain"
        />
      </div>
      <div className="font-serif font-medium whitespace-nowrap bg-white px-2 py-1 sm:px-4 sm:py-2 rounded-lg">
        <span className="text-xl sm:text-3xl md:text-4xl tracking-tight">
          <span className="text-primary">KJTS</span>
          <span className="text-[#9b87f5] ml-1 sm:ml-2">Tanjore Paintings</span>
        </span>
      </div>
    </Link>
  );
};

export default BrandLogo;
