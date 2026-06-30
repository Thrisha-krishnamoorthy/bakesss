
import Navbar from '../components/Navbar';
import Footer from '../components/Footer';

const About = () => {
  return (
    <>
      <Navbar />
      <main className="page-container pt-24 pb-16">
        <div className="max-w-4xl mx-auto">
          <h1 className="text-4xl font-serif mb-8 text-center">About Our Tanjore Painting Journey</h1>
          
          <div className="mb-12 rounded-lg overflow-hidden">
            <img
              src="about.jpg"
              alt="Our bakery"
              className="w-full h-80 object-cover"
            />
          </div>
          
          <div className="prose prose-lg max-w-none">
            <h2>Our Story</h2>
            <p>
              Founded in 1993, our Tanjore Painting Studio began as a small family atelier with a heartfelt mission — to share the splendor of traditional South Indian artistry with our community. What started as humble brushstrokes in our home workshop soon blossomed into a cherished craft house dedicated to preserving the golden legacy of Thanjavur art.

Inspired by centuries-old traditions that originated in the royal courts of the Marathas and Nayakas of Thanjavur, our artists continue to celebrate the classical essence of this sacred form. Each painting, gilded with real 22-carat gold foil and vibrant natural pigments, tells stories of devotion — from the radiant presence of Krishna to the divine grace of Goddess Lakshmi.

Over the years, our family’s passion has transformed into a legacy — blending heritage, craftsmanship, and spirituality in every masterpiece. Today, our studio stands as a symbol of timeless beauty and cultural pride, keeping alive the luminous tradition of Tanjore painting for generations to come.

            </p>
            
           
            
            <h2>Our Philosophy</h2>
            <p>
              A traditional Tanjore (Thanjavur) painting is not just an artwork but a reflection of divine devotion, vibrant detail, and meticulous technique. It is a South Indian classical art form renowned for its rich colors, embossed gesso (limestone paste) work, and radiant gold foil that creates a glowing depth unmatched by other traditional paintings.​
            </p>
            
            <p>
              The Essence of Tanjore Painting
              Originating in 17th‑century Thanjavur under the Maratha rulers, this style combined influences from Vijayanagara, Maratha, and Deccani schools of design. The artworks were originally produced as panel paintings on wooden planks (palagai padam), serving as sacred icons placed in homes and temples.​
            </p>
            
            
            
            <h2>Our Team</h2>
            <p>
              Behind every elegant creation is our dedicated team of artists. Many have trained 
              and learned their craft through years of hands-on 
              experience. What unites them all is their passion for art and their commitment to excellence.
            </p>
            
            <p>
               
              Thank you for being part of our story.
            </p>
          </div>
        </div>
      </main>
      <Footer />
    </>
  );
};

export default About;
