from flask import Flask
import os
app = Flask(__name__)
@app.route('/')
def dar():
    return """
    <html>
    <head>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
    body { margin: 0; font-family: Arial; text-align: center; background-image: url('https://images.unsplash.com/photo-1601121141461-9d6647bca1ed?w=1000'); background-size: cover; background-attachment: fixed; background-position: center; }
    .overlay { background: rgba(0,0,0,0.55); min-height: 100vh; padding-bottom: 30px; }
    h1 { color: #FFD700; font-size: 48px; margin: 0; text-shadow: 2px 2px 8px black; }
    .sous { color: white; font-size: 18px; }
    .badge { background: #FFD700; color: black; display: inline-block; padding: 5px 15px; border-radius: 20px; font-weight: bold; }
    .carte { background: rgba(255,255,255,0.95); border: 2px solid #FFD700; border-radius: 20px; padding: 15px; margin: 15px; }
    img { width: 320px; height: 320px; object-fit: cover; border-radius: 15px; border: 2px solid #FFD700; }
    h2 { color: #333; }
    .prix { color: #D4AF37; font-size: 22px; font-weight: bold; }
    button { background: #25D366; color: white; border: none; padding: 13px 28px; border-radius: 25px; font-size: 17px; font-weight: bold; }
    a { text-decoration: none; }
    .cat { color: #FFD700; font-size: 26px; margin-top: 30px; text-shadow: 1px 1px 5px black; }
    </style>
    </head>
    <body>
    <div class="overlay">
    <h1>💎 FATI BIJOUX 💎</h1>
    <p class="sous">Bijoux & Accessoires de Luxe - Settat</p>
    <div class="badge">Livraison Partout au Maroc</div>
    <h2 class="cat">BIJOUX</h2>
    <div class="carte">
    <a href="https://i.postimg.cc/Bt93Hn6W/IMG-20261125-WA0003.jpg"><img src="https://i.postimg.cc/Bt93Hn6W/IMG-20261125-WA0003.jpg"></a>
    <h2>Collier Dore Luxe</h2><p class="prix">120 DH</p>
    <a href="https://wa.me/212635965759?text=Salam Fati, bghit nchri Collier Dore b 120 DH"><button>Chri daba f WhatsApp</button></a>
    </div>
    <div class="carte">
    <a href="https://i.postimg.cc/9XGwgRdf/1796987840891.jpg"><img src="https://i.postimg.cc/9XGwgRdf/1796987840891.jpg"></a>
    <h2>Bracelet Elegant</h2><p class="prix">80 DH</p>
    <a href="https://wa.me/212635965759?text=Salam Fati, bghit nchri Bracelet b 80 DH"><button>Chri daba f WhatsApp</button></a>
    </div>
    <div class="carte">
    <a href="https://i.postimg.cc/9XGwgRdf/1796987840891.jpg"><img src="https://i.postimg.cc/9XGwgRdf/1796987840891.jpg"></a>
    <h2>Khatem Fakhmer</h2><p class="prix">50 DH</p>
    <a href="https://wa.me/212635965759?text=Salam Fati, bghit nchri Khatem b 50 DH"><button>Chri daba f WhatsApp</button></a>
    </div>
    <div class="carte">
    <a href="https://images.unsplash.com/photo-1573408301185-9146fe634ad0?w=500"><img src="https://images.unsplash.com/photo-1573408301185-9146fe634ad0?w=500"></a>
    <h2>Boucles Diamant</h2><p class="prix">60 DH</p>
    <a href="https://wa.me/212635965759?text=Salam Fati, bghit nchri Boucles b 60 DH"><button>Chri daba f WhatsApp</button></a>
    </div>
    <h2 class="cat">ACCESSOIRES</h2>
    <div class="carte">
    <a href="https://images.unsplash.com/photo-1584917865442-de89df76afd3?w=500"><img src="https://images.unsplash.com/photo-1584917865442-de89df76afd3?w=500"></a>
    <h2>Sac a Main Chic</h2><p class="prix">150 DH</p>
    <a href="https://wa.me/212635965759?text=Salam Fati, bghit nchri Sac a Main b 150 DH"><button>Chri daba f WhatsApp</button></a>
    </div>
    <div class="carte">
    <a href="https://images.unsplash.com/photo-1523170335258-f5ed11844a49?w=500"><img src="https://images.unsplash.com/photo-1523170335258-f5ed11844a49?w=500"></a>
    <h2>Montre Luxe</h2><p class="prix">200 DH</p>
    <a href="https://wa.me/212635965759?text=Salam Fati, bghit nchri Montre b 200 DH"><button>Chri daba f WhatsApp</button></a>
    </div>
    <div class="carte">
    <a href="https://images.unsplash.com/photo-1556306535-0f09a537f0a3?w=500"><img src="https://images.unsplash.com/photo-1556306535-0f09a537f0a3?w=500"></a>
    <h2>Lunettes Soleil</h2><p class="prix">90 DH</p>
    <a href="https://wa.me/212635965759?text=Salam Fati, bghit nchri Lunettes b 90 DH"><button>Chri daba f WhatsApp</button></a>
    </div>
    <p style="color:white;">© Fati Bijoux - Settat - WhatsApp: 0635-965759</p>
    </div>
    </body>
    </html>
    """
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
