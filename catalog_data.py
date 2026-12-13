import html

DEFAULT_SETTINGS = {
    'store_name': 'IPHONE HOUSE',
    'store_tagline': 'BUY | MOBILE | SELL',
    'logo_short': 'iH',
    'logo_image': '',
    'store_location': 'Suratgarh, Rajasthan',
    'announcement_bar': '🔥 Suratgarh’s Trusted Mobile Destination — New & Pre-Owned iPhones & All Top Brands Available!',
    'hero_badge': 'SURATGARH • BUY | MOBILE | SELL',
    'hero_title': 'Discover Your Next Smartphone',
    'hero_subtitle': 'Explore. Compare. Buy. All iPhone models (11 to 16 Pro Max) & every top smartphone brand under one roof.',
    'hero_btn_primary': 'Shop All Brands',
    'hero_btn_secondary': 'View iPhone Collection',
    'iphone_section_title': 'Apple iPhone Collection',
    'iphone_section_subtitle': 'Complete iPhone lineup starting from iPhone 11 up to iPhone 16 Pro Max',
    'brands_section_title': 'All Mobile Brands',
    'brands_section_subtitle': 'Choose your favourite smartphone brand with dedicated model collections',
    'featured_section_title': 'Featured Smartphones',
    'featured_section_subtitle': 'Handpicked flagship deals & store favourites',
    'latest_section_title': 'Latest Smartphones',
    'latest_section_subtitle': 'Stay ahead with the newest launches',
    'bestseller_section_title': 'Best Sellers',
    'bestseller_section_subtitle': 'Most loved smartphones by our customers',
    'why_section_title': 'Why Choose iPHONE HOUSE',
    'why_section_subtitle': 'Your satisfaction is our priority',
    'why_1_title': '100% Genuine',
    'why_1_desc': 'All smartphones are quality-checked, authentic, and backed by warranty.',
    'why_2_title': 'Best Prices',
    'why_2_desc': 'Unbeatable Suratgarh store pricing with exchange & best deals.',
    'why_3_title': '24/7 WhatsApp Support',
    'why_3_desc': 'Instant assistance on WhatsApp for pricing, stock, and bookings.',
    'reviews_section_title': 'What Our Customers Say',
    'reviews_section_subtitle': 'Real reviews from happy customers across Suratgarh',
    'contact_section_title': 'Get In Touch',
    'contact_section_subtitle': 'Have questions about availability, exchange, or pricing? Message us on WhatsApp.',
    'contact_1_name': 'Sahil Angii',
    'contact_1_phone': '9178912054090',
    'contact_1_display': '+91 78912 05490',
    'contact_2_name': 'Avi Angi',
    'contact_2_phone': '917665790002',
    'contact_2_display': '+91 76657 90002',
    'footer_description': 'Your trusted destination for premium smartphones in Suratgarh. Buy, sell, or upgrade iPhones and all leading mobile brands at the best prices.',
    'footer_copyright': '© 2026 iPHONE HOUSE Suratgarh. All rights reserved.',
    'developer_title': 'Developer: Smooth',
    'developer_contact_label': 'Contact for Site Making (8824414156)',
    'developer_contact_phone': '918824414156',
    'show_developer_title': 'true',
    'show_announcement': 'true',
    'show_featured_section': 'true',
    'show_latest_section': 'true',
    'show_bestseller_section': 'true',
    'show_iphone_section': 'true',
    'show_brand_sections': 'true',
    'show_why_section': 'true',
    'show_reviews_section': 'true',
    'show_contact_section': 'true',
    'accent_primary': '#6366f1',
    'accent_secondary': '#8b5cf6',
}

DEFAULT_BRANDS = [
    {'name': 'Apple iPhone', 'slug': 'apple-iphone', 'display_name': 'Apple iPhone', 'tagline': 'iPhone 11 to iPhone 16 Pro Max', 'emoji': '🍎', 'accent_color': '#6366f1', 'sort_order': 1},
    {'name': 'Samsung', 'slug': 'samsung', 'display_name': 'Samsung', 'tagline': 'Galaxy S, Z Fold/Flip, A & M Series', 'emoji': '📱', 'accent_color': '#3b82f6', 'sort_order': 2},
    {'name': 'OnePlus', 'slug': 'oneplus', 'display_name': 'OnePlus', 'tagline': 'Flagship Number Series & Nord', 'emoji': '⚡', 'accent_color': '#ef4444', 'sort_order': 3},
    {'name': 'Vivo', 'slug': 'vivo', 'display_name': 'Vivo', 'tagline': 'X Series Zeiss, V Series & T Series', 'emoji': '📸', 'accent_color': '#0ea5e9', 'sort_order': 4},
    {'name': 'Oppo', 'slug': 'oppo', 'display_name': 'Oppo', 'tagline': 'Find X, Reno & F Series', 'emoji': '✨', 'accent_color': '#10b981', 'sort_order': 5},
    {'name': 'Realme', 'slug': 'realme', 'display_name': 'Realme', 'tagline': 'GT Flagships, Number & Narzo Series', 'emoji': '🚀', 'accent_color': '#eab308', 'sort_order': 6},
    {'name': 'Redmi', 'slug': 'redmi', 'display_name': 'Redmi', 'tagline': 'Redmi Note & Value 5G Series', 'emoji': '🔥', 'accent_color': '#f97316', 'sort_order': 7},
    {'name': 'Xiaomi', 'slug': 'xiaomi', 'display_name': 'Xiaomi', 'tagline': 'Xiaomi Leica Flagship Series', 'emoji': '🌟', 'accent_color': '#fb923c', 'sort_order': 8},
    {'name': 'POCO', 'slug': 'poco', 'display_name': 'POCO', 'tagline': 'Performance F, X & M Series', 'emoji': '🎮', 'accent_color': '#facc15', 'sort_order': 9},
    {'name': 'iQOO', 'slug': 'iqoo', 'display_name': 'iQOO', 'tagline': 'Monster Gaming & Z Series', 'emoji': '🏆', 'accent_color': '#f59e0b', 'sort_order': 10},
    {'name': 'Motorola', 'slug': 'motorola', 'display_name': 'Motorola', 'tagline': 'Edge, Razr Foldables & Moto G', 'emoji': '🦋', 'accent_color': '#8b5cf6', 'sort_order': 11},
    {'name': 'Google Pixel', 'slug': 'google-pixel', 'display_name': 'Google Pixel', 'tagline': 'Pure AI & Tensor Camera Flagships', 'emoji': '🎨', 'accent_color': '#22c55e', 'sort_order': 12},
    {'name': 'Nothing', 'slug': 'nothing', 'display_name': 'Nothing', 'tagline': 'Glyph Interface & CMF Phones', 'emoji': '⚪', 'accent_color': '#e5e7eb', 'sort_order': 13},
    {'name': 'Infinix', 'slug': 'infinix', 'display_name': 'Infinix', 'tagline': 'GT Gaming, Note & Zero Series', 'emoji': '💎', 'accent_color': '#06b6d4', 'sort_order': 14},
    {'name': 'Tecno', 'slug': 'tecno', 'display_name': 'Tecno', 'tagline': 'Phantom Fold, Camon & Pova', 'emoji': '🔷', 'accent_color': '#2563eb', 'sort_order': 15},
    {'name': 'Lava', 'slug': 'lava', 'display_name': 'Lava', 'tagline': 'Agni & Blaze Made in India 5G', 'emoji': '🇮🇳', 'accent_color': '#ec4899', 'sort_order': 16},
]

DEFAULT_REVIEWS = [
    {
        'customer_name': 'Rahul Sharma',
        'initials': 'RS',
        'rating': 5,
        'comment': 'Excellent service! Got my iPhone at the best price in Suratgarh. The WhatsApp support was very helpful.',
        'is_active': True,
    },
    {
        'customer_name': 'Priya Kumar',
        'initials': 'PK',
        'rating': 5,
        'comment': 'Bought Samsung S24 Ultra from here. 100% genuine product with official warranty. Highly recommended!',
        'is_active': True,
    },
    {
        'customer_name': 'Amit Verma',
        'initials': 'AV',
        'rating': 5,
        'comment': 'Best mobile shop in Suratgarh! All brands and iPhone models available at great prices.',
        'is_active': True,
    },
]


def _p(name, brand, category, orig, sell, ram, storage, colour, specs, desc,
       stock=10, condition='New', warranty='1 Year Brand Warranty',
       featured=False, best_seller=False, latest=False):
    return {
        'name': name,
        'brand': brand,
        'category': category,
        'original_price': float(orig),
        'selling_price': float(sell),
        'discount': float(max(0, orig - sell)),
        'ram': ram,
        'storage': storage,
        'colour': colour,
        'specifications': specs,
        'description': desc,
        'stock': stock,
        'condition': condition,
        'warranty': warranty,
        'images': '[]',
        'is_featured': featured,
        'is_best_seller': best_seller,
        'is_latest': latest,
        'is_demo': False,
    }


DEFAULT_PRODUCTS = [
    # ================= APPLE iPHONE (11 to 16 Pro Max) =================
    _p('iPhone 11', 'Apple iPhone', 'iPhone 11 Series', 49900, 32999, '4GB', '64GB, 128GB', 'Black, White, Purple, Green, Red',
       'A13 Bionic chip, 6.1-inch Liquid Retina HD display, Dual 12MP Ultra Wide & Wide cameras',
       'Classic iPhone 11 with powerful A13 Bionic performance and dual-camera system.', stock=8, condition='New', warranty='1 Year Warranty', best_seller=True),
    _p('iPhone 11 Pro', 'Apple iPhone', 'iPhone 11 Series', 79900, 41999, '4GB', '64GB, 256GB', 'Midnight Green, Space Gray, Silver, Gold',
       'A13 Bionic chip, 5.8-inch Super Retina XDR OLED, Triple 12MP Pro cameras',
       'Compact Pro iPhone with triple camera system and Super Retina XDR display.', stock=5, condition='Used', warranty='6 Months Store Warranty'),
    _p('iPhone 11 Pro Max', 'Apple iPhone', 'iPhone 11 Series', 89900, 46999, '4GB', '64GB, 256GB, 512GB', 'Midnight Green, Space Gray, Gold, Silver',
       'A13 Bionic chip, 6.5-inch Super Retina XDR OLED, Triple 12MP Pro cameras, All-day battery',
       'Big-screen iPhone 11 Pro Max with long battery life and pro triple cameras.', stock=4, condition='Used', warranty='6 Months Store Warranty'),

    _p('iPhone 12 Mini', 'Apple iPhone', 'iPhone 12 Series', 59900, 34999, '4GB', '64GB, 128GB, 256GB', 'Black, White, Blue, Green, Purple',
       'A14 Bionic chip, 5.4-inch Super Retina XDR OLED, 5G capable, Dual 12MP cameras',
       'Ultra-compact 5G iPhone with OLED screen and flagship A14 Bionic speed.', stock=5, condition='Used', warranty='6 Months Store Warranty'),
    _p('iPhone 12', 'Apple iPhone', 'iPhone 12 Series', 59900, 39999, '4GB', '64GB, 128GB, 256GB', 'Black, White, Blue, Purple, Green, Red',
       'A14 Bionic chip, 6.1-inch Super Retina XDR OLED, Ceramic Shield, 5G, MagSafe',
       'Sleek flat-edge 5G iPhone 12 with Super Retina XDR OLED display.', stock=10, best_seller=True),
    _p('iPhone 12 Pro', 'Apple iPhone', 'iPhone 12 Series', 99900, 51999, '6GB', '128GB, 256GB, 512GB', 'Pacific Blue, Graphite, Gold, Silver',
       'A14 Bionic chip, 6.1-inch Super Retina XDR OLED, LiDAR Scanner, Triple 12MP ProRAW',
       'Stainless steel iPhone 12 Pro with LiDAR scanner and Apple ProRAW.', stock=5, condition='Used', warranty='6 Months Store Warranty'),
    _p('iPhone 12 Pro Max', 'Apple iPhone', 'iPhone 12 Series', 119900, 56999, '6GB', '128GB, 256GB, 512GB', 'Pacific Blue, Graphite, Gold, Silver',
       'A14 Bionic chip, 6.7-inch Super Retina XDR OLED, Sensor-shift OIS, LiDAR Scanner',
       'Pro Max display and advanced low-light camera system.', stock=4, condition='Used', warranty='6 Months Store Warranty'),

    _p('iPhone 13 Mini', 'Apple iPhone', 'iPhone 13 Series', 64900, 42999, '4GB', '128GB, 256GB', 'Midnight, Starlight, Blue, Pink, Green',
       'A15 Bionic chip, 5.4-inch Super Retina XDR OLED, Cinematic Mode, 5G',
       'Pocket-friendly powerhouse with A15 Bionic and Cinematic video mode.', stock=4, condition='New'),
    _p('iPhone 13', 'Apple iPhone', 'iPhone 13 Series', 59900, 47999, '4GB', '128GB, 256GB, 512GB', 'Midnight, Starlight, Blue, Pink, Green',
       'A15 Bionic chip, 6.1-inch Super Retina XDR OLED, Diagonal Dual 12MP cameras',
       'India’s favourite iPhone 13 with all-day battery and Cinematic camera.', stock=15, featured=True, best_seller=True),
    _p('iPhone 13 Pro', 'Apple iPhone', 'iPhone 13 Series', 109900, 64999, '6GB', '128GB, 256GB, 512GB', 'Sierra Blue, Graphite, Gold, Alpine Green',
       'A15 Bionic chip, 6.1-inch ProMotion 120Hz OLED, Macro & 3x Telephoto Pro cameras',
       '120Hz ProMotion smoothness with ProRes video and macro photography.', stock=5, condition='Used', warranty='6 Months Store Warranty'),
    _p('iPhone 13 Pro Max', 'Apple iPhone', 'iPhone 13 Series', 129900, 71999, '6GB', '128GB, 256GB, 512GB, 1TB', 'Sierra Blue, Graphite, Gold, Alpine Green',
       'A15 Bionic chip, 6.7-inch ProMotion 120Hz OLED, Epic battery life, Pro cameras',
       'Legendary battery life and 6.7-inch 120Hz ProMotion display.', stock=5, condition='Used', warranty='6 Months Store Warranty'),

    _p('iPhone 14', 'Apple iPhone', 'iPhone 14 Series', 69900, 56999, '6GB', '128GB, 256GB, 512GB', 'Midnight, Starlight, Blue, Purple, Yellow',
       'A15 Bionic (5-core GPU), 6.1-inch Super Retina XDR, Photonic Engine, Crash Detection',
       'Reliable everyday flagship with enhanced low-light Photonic Engine.', stock=12, best_seller=True),
    _p('iPhone 14 Plus', 'Apple iPhone', 'iPhone 14 Series', 79900, 63999, '6GB', '128GB, 256GB, 512GB', 'Midnight, Starlight, Blue, Purple, Yellow',
       'A15 Bionic (5-core GPU), 6.7-inch Super Retina XDR, Massive battery life',
       'Big 6.7-inch screen and incredible battery endurance.', stock=8),
    _p('iPhone 14 Pro', 'Apple iPhone', 'iPhone 14 Series', 129900, 89999, '6GB', '128GB, 256GB, 512GB', 'Deep Purple, Space Black, Silver, Gold',
       'A16 Bionic chip, Dynamic Island, 48MP Main camera, Always-On 120Hz display',
       'Dynamic Island debut with 48MP Pro camera and Always-On display.', stock=6, best_seller=True),
    _p('iPhone 14 Pro Max', 'Apple iPhone', 'iPhone 14 Series', 139900, 96999, '6GB', '128GB, 256GB, 512GB, 1TB', 'Deep Purple, Space Black, Silver, Gold',
       'A16 Bionic chip, 6.7-inch ProMotion Always-On OLED, Dynamic Island, 48MP ProRAW',
       'Flagship 6.7-inch Dynamic Island experience with 48MP Pro camera.', stock=5),

    _p('iPhone 15', 'Apple iPhone', 'iPhone 15 Series', 79900, 66999, '6GB', '128GB, 256GB, 512GB', 'Black, Blue, Green, Yellow, Pink',
       'A16 Bionic chip, Dynamic Island, 48MP Main camera, USB-C, Colour-infused glass',
       'Dynamic Island, 48MP Main camera, and universal USB-C charging.', stock=14, featured=True, best_seller=True),
    _p('iPhone 15 Plus', 'Apple iPhone', 'iPhone 15 Series', 89900, 74999, '6GB', '128GB, 256GB, 512GB', 'Black, Blue, Green, Yellow, Pink',
       'A16 Bionic chip, 6.7-inch Super Retina XDR, Dynamic Island, 48MP camera, USB-C',
       'Large 6.7-inch Dynamic Island iPhone with marathon battery.', stock=9),
    _p('iPhone 15 Pro', 'Apple iPhone', 'iPhone 15 Series', 134900, 109999, '8GB', '128GB, 256GB, 512GB, 1TB', 'Natural Titanium, Blue Titanium, White Titanium, Black Titanium',
       'A17 Pro chip, Aerospace-grade Titanium, Action Button, 48MP Pro camera, USB-C 10Gbps',
       'Lightweight Titanium design powered by the 3nm A17 Pro chip.', stock=8, featured=True),
    _p('iPhone 15 Pro Max', 'Apple iPhone', 'iPhone 15 Series', 159900, 129999, '8GB', '256GB, 512GB, 1TB', 'Natural Titanium, Blue Titanium, White Titanium, Black Titanium',
       'A17 Pro chip, 6.7-inch 120Hz ProMotion, 5x Tetraprism Telephoto Zoom, Titanium',
       'Pro Max Titanium flagship with 5x Optical Zoom and A17 Pro performance.', stock=10, featured=True, best_seller=True),

    _p('iPhone 16', 'Apple iPhone', 'iPhone 16 Series', 79900, 74999, '8GB', '128GB, 256GB, 512GB', 'Ultramarine, Teal, Pink, White, Black',
       'A18 chip, Apple Intelligence ready, Camera Control, Action Button, 48MP Fusion camera',
       'Built for Apple Intelligence with A18 chip and dedicated Camera Control.', stock=15, featured=True, latest=True),
    _p('iPhone 16 Plus', 'Apple iPhone', 'iPhone 16 Series', 89900, 84999, '8GB', '128GB, 256GB, 512GB', 'Ultramarine, Teal, Pink, White, Black',
       'A18 chip, 6.7-inch Super Retina XDR, Camera Control, 48MP Fusion camera, Big battery',
       '6.7-inch iPhone 16 Plus with A18 power and Camera Control.', stock=10, latest=True),
    _p('iPhone 16 Pro', 'Apple iPhone', 'iPhone 16 Series', 119900, 114999, '8GB', '128GB, 256GB, 512GB, 1TB', 'Desert Titanium, Natural Titanium, White Titanium, Black Titanium',
       'A18 Pro chip, 6.3-inch 120Hz ProMotion OLED, 5x Telephoto, 4K 120fps Dolby Vision',
       'Larger 6.3-inch Pro display, Desert Titanium finish, and 4K 120fps Pro video.', stock=10, featured=True, latest=True),
    _p('iPhone 16 Pro Max', 'Apple iPhone', 'iPhone 16 Series', 144900, 137999, '8GB', '256GB, 512GB, 1TB', 'Desert Titanium, Natural Titanium, White Titanium, Black Titanium',
       'A18 Pro chip, 6.9-inch Super Retina XDR ProMotion, 48MP Ultra Wide + 5x Telephoto',
       'The largest and most advanced iPhone ever with 6.9-inch display and A18 Pro.', stock=12, featured=True, best_seller=True, latest=True),
    _p('iPhone 16e', 'Apple iPhone', 'iPhone 16 Series', 59900, 56999, '8GB', '128GB, 256GB, 512GB', 'Black, White',
       'A18 chip, 6.1-inch OLED, 48MP 2-in-1 camera, Apple C1 modem, USB-C',
       'Affordable A18-powered iPhone built for Apple Intelligence with great battery.', stock=10, latest=True),

    # ================= SAMSUNG =================
    _p('Samsung Galaxy S25 Ultra', 'Samsung', 'Galaxy S Series', 129999, 124999, '12GB', '256GB, 512GB, 1TB', 'Titanium Silverblue, Titanium Black, Titanium Gray',
       'Snapdragon 8 Elite for Galaxy, 6.9-inch QHD+ Dynamic AMOLED 2X, 200MP Quad Telephoto, S Pen',
       'Next-gen Galaxy AI flagship with Snapdragon 8 Elite and 200MP pro camera.', stock=8, featured=True, latest=True),
    _p('Samsung Galaxy S25+', 'Samsung', 'Galaxy S Series', 99999, 94999, '12GB', '256GB, 512GB', 'Navy, Silver Shadow, Icyblue, Mint',
       'Snapdragon 8 Elite for Galaxy, 6.7-inch QHD+ 120Hz AMOLED, 50MP Triple Camera',
       'Slim QHD+ flagship with Galaxy AI and Snapdragon 8 Elite power.', stock=7, latest=True),
    _p('Samsung Galaxy S25', 'Samsung', 'Galaxy S Series', 80999, 76999, '12GB', '128GB, 256GB, 512GB', 'Navy, Silver Shadow, Icyblue, Mint',
       'Snapdragon 8 Elite for Galaxy, 6.2-inch FHD+ 120Hz AMOLED, 50MP Camera',
       'Compact Android flagship packed with Galaxy AI and pro performance.', stock=9, latest=True),
    _p('Samsung Galaxy S24 Ultra', 'Samsung', 'Galaxy S Series', 134999, 109999, '12GB', '256GB, 512GB, 1TB', 'Titanium Gray, Titanium Black, Titanium Violet',
       'Snapdragon 8 Gen 3, 6.8-inch QHD+ Gorilla Armor, 200MP camera, Built-in S Pen',
       'Titanium Galaxy S24 Ultra with Circle to Search, S Pen, and 100x Space Zoom.', stock=10, featured=True, best_seller=True),
    _p('Samsung Galaxy S24+', 'Samsung', 'Galaxy S Series', 99999, 79999, '12GB', '256GB, 512GB', 'Onyx Black, Cobalt Violet',
       '6.7-inch QHD+ Dynamic AMOLED 2X, Galaxy AI, 50MP Triple Camera, 4900mAh',
       'Vibrant QHD+ Galaxy AI smartphone with flagship display and cameras.', stock=6),
    _p('Samsung Galaxy S24', 'Samsung', 'Galaxy S Series', 74999, 59999, '8GB', '128GB, 256GB', 'Amber Yellow, Onyx Black, Cobalt Violet',
       '6.2-inch Dynamic AMOLED 2X 120Hz, Galaxy AI, 50MP Camera',
       'Handy flagship Galaxy phone with 7 years of OS upgrades.', stock=8),
    _p('Samsung Galaxy S24 FE', 'Samsung', 'Galaxy S Series', 59999, 49999, '8GB', '128GB, 256GB', 'Blue, Graphite, Mint',
       '6.7-inch Dynamic AMOLED 2X 120Hz, Galaxy AI, 50MP Triple Camera, IP68',
       'Flagship Galaxy AI features and triple camera at Fan Edition value.', stock=10, latest=True),
    _p('Samsung Galaxy S23 Ultra', 'Samsung', 'Galaxy S Series', 124999, 84999, '12GB', '256GB, 512GB', 'Phantom Black, Green, Cream',
       'Snapdragon 8 Gen 2, 6.8-inch QHD+ AMOLED, 200MP Nightography Camera, S Pen',
       'Iconic S23 Ultra with 10x Optical Zoom and Snapdragon 8 Gen 2.', stock=6, best_seller=True),
    _p('Samsung Galaxy S23 5G', 'Samsung', 'Galaxy S Series', 74999, 44999, '8GB', '128GB, 256GB', 'Phantom Black, Cream, Green',
       'Snapdragon 8 Gen 2, 6.1-inch Dynamic AMOLED 2X, 50MP Nightography',
       'Compact Snapdragon flagship favourite with incredible value.', stock=9, best_seller=True),
    _p('Samsung Galaxy Z Fold6', 'Samsung', 'Galaxy Z Series', 164999, 149999, '12GB', '256GB, 512GB, 1TB', 'Silver Shadow, Pink, Navy',
       'Snapdragon 8 Gen 3, 7.6-inch Foldable AMOLED + 6.3-inch Cover, Galaxy AI, IP48',
       'Ultra-slim foldable workstation with dual 120Hz AMOLED displays.', stock=4, latest=True),
    _p('Samsung Galaxy Z Flip6', 'Samsung', 'Galaxy Z Series', 109999, 94999, '12GB', '256GB, 512GB', 'Silver Shadow, Blue, Mint, Yellow',
       'Snapdragon 8 Gen 3, 6.7-inch Foldable AMOLED, 3.4-inch FlexWindow, 50MP Camera',
       'Pocketable flip foldable with FlexCam 50MP sensor and Galaxy AI.', stock=5, latest=True),
    _p('Samsung Galaxy A55 5G', 'Samsung', 'Galaxy A Series', 42999, 36999, '8GB, 12GB', '128GB, 256GB', 'Awesome Iceblue, Awesome Navy',
       'Exynos 1480, 6.6-inch Super AMOLED 120Hz, Metal Frame, 50MP OIS, IP67',
       'Premium metal-and-glass Galaxy A55 with OIS camera and IP67 rating.', stock=12, best_seller=True),
    _p('Samsung Galaxy A35 5G', 'Samsung', 'Galaxy A Series', 33999, 27999, '8GB', '128GB, 256GB', 'Awesome Lilac, Awesome Navy, Awesome Iceblue',
       'Exynos 1380, 6.6-inch sAMOLED 120Hz, 50MP OIS, Gorilla Glass Victus+, IP67',
       'Stylish mid-range 5G phone with IP67 water resistance and Knox security.', stock=14),
    _p('Samsung Galaxy A16 5G', 'Samsung', 'Galaxy A Series', 19999, 17999, '8GB', '128GB, 256GB', 'Blue Black, Light Green, Gold',
       '6.7-inch FHD+ Super AMOLED 90Hz, 50MP Triple Camera, 5000mAh, 6 OS Upgrades',
       'Reliable budget 5G AMOLED phone with 6 years of OS updates.', stock=16),
    _p('Samsung Galaxy M35 5G', 'Samsung', 'Galaxy M Series', 24499, 18999, '6GB, 8GB', '128GB, 256GB', 'Moonlight Blue, Daybreak Blue, Thunder Grey',
       'Exynos 1380, 6.6-inch sAMOLED 120Hz, 6000mAh Battery, 50MP OIS',
       'Monster 6000mAh battery with Vapour Cooling Chamber and 120Hz AMOLED.', stock=15),
    _p('Samsung Galaxy F55 5G', 'Samsung', 'Galaxy F Series', 28999, 24999, '8GB, 12GB', '128GB, 256GB', 'Apricot Crush, Raisin Black',
       'Snapdragon 7 Gen 1, Vegan Leather back, 6.7-inch sAMOLED+ 120Hz, 50MP Selfie & OIS',
       'Classy vegan leather design with 50MP front and rear OIS cameras.', stock=10),

    # ================= ONEPLUS =================
    _p('OnePlus 13', 'OnePlus', 'OnePlus Number Series', 69999, 67999, '12GB, 16GB', '256GB, 512GB', 'Midnight Ocean, Black Eclipse, Arctic Dawn',
       'Snapdragon 8 Elite, 6.82-inch 2K ProXDR LTPO, 6000mAh Silicon-Carbon, Hasselblad 50MP',
       '2025 flagship with Snapdragon 8 Elite, 6000mAh battery & IP69 rating.', stock=10, featured=True, latest=True),
    _p('OnePlus 13R', 'OnePlus', 'OnePlus Number Series', 42999, 41999, '12GB, 16GB', '256GB, 512GB', 'Nebula Noir, Astral Trail',
       'Snapdragon 8 Gen 3, 6.78-inch 1.5K LTPO AMOLED, 6000mAh, 50MP Telephoto',
       'Flat-display flagship killer with Snapdragon 8 Gen 3 and 6000mAh battery.', stock=12, latest=True),
    _p('OnePlus 12', 'OnePlus', 'OnePlus Number Series', 64999, 57999, '12GB, 16GB', '256GB, 512GB', 'Flowy Emerald, Silky Black, Glacial White',
       'Snapdragon 8 Gen 3, 6.82-inch 2K LTPO AMOLED, 50MP Hasselblad + 64MP 3x Periscope, 100W',
       'Smooth beyond belief with 100W SUPERVOOC and Hasselblad cameras.', stock=10, best_seller=True),
    _p('OnePlus 12R', 'OnePlus', 'OnePlus Number Series', 42999, 37999, '8GB, 16GB', '128GB, 256GB', 'Cool Blue, Iron Gray, Sunset Dune',
       'Snapdragon 8 Gen 2, 6.78-inch LTPO 4.0 AMOLED, 5500mAh, 100W SUPERVOOC',
       'Top gaming & battery value with 100W fast charging.', stock=14, best_seller=True),
    _p('OnePlus 11 5G', 'OnePlus', 'OnePlus Number Series', 56999, 46999, '8GB, 16GB', '128GB, 256GB', 'Titan Black, Eternal Green',
       'Snapdragon 8 Gen 2, 6.7-inch 2K AMOLED, 50MP Hasselblad, 100W charging',
       'Sleek Hasselblad-tuned flagship with 2K 120Hz AMOLED display.', stock=6),
    _p('OnePlus 11R 5G', 'OnePlus', 'OnePlus Number Series', 39999, 29999, '8GB, 16GB', '128GB, 256GB', 'Galactic Silver, Sonic Black',
       'Snapdragon 8+ Gen 1, 6.74-inch 120Hz AMOLED, 50MP IMX890, 100W SUPERVOOC',
       'Smooth performance powerhouse at an unbeatable price.', stock=10),
    _p('OnePlus Open', 'OnePlus', 'OnePlus Foldable', 139999, 119999, '16GB', '512GB', 'Emerald Dusk, Voyager Black, Crimson Shadow',
       'Snapdragon 8 Gen 2, 7.82-inch 2K Flexi-fluid AMOLED, Hasselblad 64MP 3x Periscope',
       'Lightweight flagship foldable with Open Canvas multitasking.', stock=3),
    _p('OnePlus Nord 4', 'OnePlus', 'OnePlus Nord Series', 32999, 28999, '8GB, 12GB', '128GB, 256GB', 'Obsidian Midnight, Mercurial Silver, Oasis Green',
       'Snapdragon 7+ Gen 3, Metal Unibody, 6.74-inch 120Hz AMOLED, 5500mAh, 100W',
       'Only metal unibody 5G phone with AI features and 4 years OS updates.', stock=15, best_seller=True),
    _p('OnePlus Nord CE 4', 'OnePlus', 'OnePlus Nord Series', 24999, 22999, '8GB', '128GB, 256GB', 'Dark Chrome, Celadon Marble',
       'Snapdragon 7 Gen 3, 6.7-inch 120Hz AMOLED, 5500mAh, 100W SUPERVOOC',
       'Fastest charging Nord with 100W adapter in the box.', stock=16),
    _p('OnePlus Nord CE 4 Lite', 'OnePlus', 'OnePlus Nord Series', 19999, 17999, '8GB', '128GB, 256GB', 'Super Silver, Mega Blue, Ultra Orange',
       'Snapdragon 695, 6.67-inch 120Hz AMOLED, 5500mAh, 80W SUPERVOOC, 50MP Sony LYT-600',
       'Budget Nord with Sony OIS camera and 80W fast charging.', stock=18),

    # ================= VIVO =================
    _p('Vivo X200 Pro', 'Vivo', 'Vivo X Series', 94999, 91999, '16GB', '512GB', 'Titanium Grey, Cosmos Black',
       'Dimensity 9400, 6.78-inch LTPO AMOLED, 200MP ZEISS APO Telephoto, 6000mAh, IP69',
       'Flagship camera king with 200MP ZEISS APO Telephoto lens & V3+ chip.', stock=6, featured=True, latest=True),
    _p('Vivo X200', 'Vivo', 'Vivo X Series', 65999, 63999, '12GB, 16GB', '256GB, 512GB', 'Natural Green, Cosmos Black',
       'Dimensity 9400, 6.67-inch AMOLED, 50MP ZEISS Triple Camera, 5800mAh, 90W',
       'Compact ZEISS flagship powered by Dimensity 9400.', stock=8, latest=True),
    _p('Vivo X100 Pro', 'Vivo', 'Vivo X Series', 89999, 79999, '16GB', '512GB', 'Asteroid Black',
       'Dimensity 9300, 6.78-inch 120Hz AMOLED, 50MP 1-inch ZEISS APO Camera, 100W',
       'Studio-grade ZEISS multifocal portraits and 1-inch main sensor.', stock=6),
    _p('Vivo V40 Pro', 'Vivo', 'Vivo V Series', 54999, 49999, '8GB, 12GB', '256GB, 512GB', 'Ganges Blue, Titanium Grey',
       'Dimensity 9200+, 6.78-inch 120Hz AMOLED, Triple 50MP ZEISS Cameras, 5500mAh, IP68',
       'Slim portrait flagship co-engineered with ZEISS and Aura Light.', stock=10, best_seller=True),
    _p('Vivo V40', 'Vivo', 'Vivo V Series', 36999, 34999, '8GB, 12GB', '128GB, 256GB, 512GB', 'Lotus Purple, Ganges Blue, Titanium Grey',
       'Snapdragon 7 Gen 3, Dual 50MP ZEISS Cameras + 50MP Selfie, 5500mAh, IP68',
       'Ultra-slim 5500mAh smartphone with ZEISS Multifocal Portrait.', stock=12, latest=True),
    _p('Vivo V40e', 'Vivo', 'Vivo V Series', 28999, 26999, '8GB', '128GB, 256GB', 'Royal Bronze, Mint Green',
       'Dimensity 7300, 6.77-inch 3D Curved AMOLED, 50MP Sony IMX882, 5500mAh, 80W',
       'Sleek curved AMOLED portrait phone with 80W FlashCharge.', stock=12),
    _p('Vivo V30 Pro', 'Vivo', 'Vivo V Series', 41999, 37999, '8GB, 12GB', '256GB, 512GB', 'Andaman Blue, Classic Black',
       'Dimensity 8200, Triple 50MP ZEISS Pro Portrait, Aura Light, 5000mAh 80W',
       'Slim studio-quality portrait smartphone with Aura Light.', stock=7),
    _p('Vivo T3 Ultra', 'Vivo', 'Vivo T Series', 33999, 31999, '8GB, 12GB', '128GB, 256GB', 'Lunar Gray, Frost Green',
       'Dimensity 9200+, 6.78-inch 1.5K Curved AMOLED, 50MP Sony IMX921 OIS, 5500mAh, IP68',
       'Performance beast in the T-series with Dimensity 9200+ and IP68.', stock=12, latest=True),
    _p('Vivo T3 Pro 5G', 'Vivo', 'Vivo T Series', 24999, 22999, '8GB', '128GB, 256GB', 'Sandstone Orange, Emerald Green',
       'Snapdragon 7 Gen 3, 6.77-inch Curved AMOLED 4500nits, 5500mAh 80W',
       'Brightest curved display with vegan leather and 80W fast charging.', stock=14),
    _p('Vivo T3 5G', 'Vivo', 'Vivo T Series', 19999, 17999, '8GB', '128GB, 256GB', 'Cosmic Blue, Crystal Flake',
       'Dimensity 7200, 6.67-inch 120Hz AMOLED, 50MP Sony IMX882 OIS, 44W',
       'Fastest mid-range 5G phone with Sony OIS camera.', stock=16),
    _p('Vivo Y200 Pro 5G', 'Vivo', 'Vivo Y Series', 24999, 21999, '8GB', '128GB', 'Silk Black, Silk Green',
       'Snapdragon 695, Slimmest 3D Curved AMOLED, 64MP OIS Anti-Shake, 5000mAh',
       'Elegant slim 3D curved design with 64MP OIS camera.', stock=12),
    _p('Vivo Y28 5G', 'Vivo', 'Vivo Y Series', 15499, 13999, '4GB, 6GB, 8GB', '128GB', 'Glitter Aqua, Crystal Purple',
       'Dimensity 6020, 6.56-inch 90Hz display, 50MP Camera, 5000mAh',
       'Dependable entry 5G smartphone with stylish finish.', stock=18),

    # ================= OPPO =================
    _p('Oppo Find X8 Pro', 'Oppo', 'Oppo Find Series', 99999, 96999, '16GB', '512GB', 'Space Black, Pearl White',
       'Dimensity 9400, 6.78-inch LTPO AMOLED, Quad 50MP Hasselblad Dual Periscope, 5910mAh',
       'Pro Hasselblad dual-periscope camera flagship with Camera Control button.', stock=5, featured=True, latest=True),
    _p('Oppo Find X8', 'Oppo', 'Oppo Find Series', 69999, 67999, '12GB, 16GB', '256GB, 512GB', 'Star Grey, Space Black',
       'Dimensity 9400, 6.59-inch AMOLED, Triple 50MP Hasselblad Camera, 5630mAh 80W',
       'Sleek Hasselblad flagship with compact 6.59-inch display.', stock=7, latest=True),
    _p('Oppo Find X7 Ultra', 'Oppo', 'Oppo Find Series', 99999, 89999, '16GB', '256GB, 512GB', 'Ocean Blue, Sepia Brown',
       'Snapdragon 8 Gen 3, 6.82-inch 2K AMOLED, Quad 50MP Hasselblad 1-inch Sensor',
       'Master photography flagship with dual periscope telephoto.', stock=4),
    _p('Oppo Reno 13 Pro 5G', 'Oppo', 'Oppo Reno Series', 49999, 47999, '12GB', '256GB, 512GB', 'Graphite Grey, Mist Lavender',
       'Dimensity 8350, 6.83-inch Quad-Curved AMOLED, 50MP 3.5x Telephoto, IP69, 5800mAh',
       'AI Portrait & underwater photography ready with IP69 durability.', stock=10, latest=True),
    _p('Oppo Reno 13 5G', 'Oppo', 'Oppo Reno Series', 37999, 35999, '8GB', '128GB, 256GB', 'Luminous Blue, Ivory White',
       'Dimensity 8350, 6.59-inch 120Hz AMOLED, 50MP OIS + 50MP Selfie, 5600mAh 80W, IP69',
       'Sculpted glass design with AI Livephoto and IP69 protection.', stock=12, latest=True),
    _p('Oppo Reno 12 Pro 5G', 'Oppo', 'Oppo Reno Series', 36999, 33999, '12GB', '256GB, 512GB', 'Sunset Gold, Space Brown',
       'Dimensity 7300-Energy, 6.7-inch Quad-Curved AMOLED, 50MP Telephoto, 80W',
       'GenAI features like AI Eraser 2.0 and AI Best Face.', stock=10, best_seller=True),
    _p('Oppo Reno 12 5G', 'Oppo', 'Oppo Reno Series', 32999, 29999, '8GB', '256GB', 'Astro Silver, Matte Brown, Sunset Peach',
       'Dimensity 7300-Energy, 6.7-inch Curved AMOLED, 50MP Sony LYT-600 OIS, 80W',
       'Stylish everyday AI smartphone with 80W SUPERVOOC.', stock=11),
    _p('Oppo F27 Pro+ 5G', 'Oppo', 'Oppo F Series', 27999, 24999, '8GB', '128GB, 256GB', 'Dusk Pink, Midnight Navy',
       'Dimensity 7050, IP69 Waterproof, 360° Armour Body, 6.7-inch Curved AMOLED, 67W',
       'India’s first IP69 waterproof smartphone with damage-proof armour body.', stock=14, best_seller=True),
    _p('Oppo F27 5G', 'Oppo', 'Oppo F Series', 22999, 19999, '8GB', '128GB, 256GB', 'Emerald Green, Amber Orange',
       'Dimensity 6300, Halo Light Camera Ring, 6.67-inch 120Hz AMOLED, 5000mAh 45W',
       'Cosmos Ring design with Halo Light and AI Studio features.', stock=15),
    _p('Oppo A3 Pro 5G', 'Oppo', 'Oppo A Series', 17999, 16999, '8GB', '128GB, 256GB', 'Moonlight Purple, Starry Black',
       'Dimensity 6300, MIL-STD-810H Shock Resistance, 5100mAh, 45W SUPERVOOC',
       'Ultra-tough everyday 5G phone with splash touch display.', stock=16),
    _p('Oppo K12x 5G', 'Oppo', 'Oppo K Series', 12999, 11999, '6GB, 8GB', '128GB, 256GB', 'Breeze Blue, Midnight Violet',
       'Dimensity 6300, 360° Damage-Proof Armour Body, 5100mAh, 45W SUPERVOOC',
       'Rugged and sleek budget 5G smartphone with 45W fast charge.', stock=20),

    # ================= REALME =================
    _p('Realme GT 7 Pro', 'Realme', 'Realme GT Series', 59999, 56999, '12GB, 16GB', '256GB, 512GB', 'Mars Orange, Galaxy Grey',
       'Snapdragon 8 Elite, 6.78-inch Eco2 OLED Plus, 50MP Periscope, 5800mAh 120W, IP69',
       'India’s first Snapdragon 8 Elite flagship with underwater photography mode.', stock=8, featured=True, latest=True),
    _p('Realme GT 6', 'Realme', 'Realme GT Series', 40999, 36999, '8GB, 12GB, 16GB', '256GB, 512GB', 'Fluid Silver, Razor Green',
       'Snapdragon 8s Gen 3, 6000nits Hyper Display, 50MP Sony LYT-808 OIS, 5500mAh 120W',
       'AI Flagship Killer with 6000nits ultra-bright display and 120W charging.', stock=10, best_seller=True),
    _p('Realme GT 6T', 'Realme', 'Realme GT Series', 30999, 27999, '8GB, 12GB', '128GB, 256GB, 512GB', 'Fluid Silver, Razor Green, Miracle Purple',
       'Snapdragon 7+ Gen 3, 6000nits LTPO AMOLED, 5500mAh, 120W SUPERVOOC',
       'Top gaming performance under ₹30,000 with 120W fast charge.', stock=14),
    _p('Realme 14 Pro+ 5G', 'Realme', 'Realme Number Series', 29999, 28999, '8GB, 12GB', '128GB, 256GB', 'Pearl White, Suede Grey, Bikaner Purple',
       'Snapdragon 7s Gen 3, Cold-Sensitive Color Changing Back, 50MP 3x Periscope, 6000mAh, IP69',
       'World’s first cold-sensitive colour-changing phone with 6000mAh battery.', stock=12, latest=True),
    _p('Realme 13 Pro+ 5G', 'Realme', 'Realme Number Series', 32999, 29999, '8GB, 12GB', '256GB, 512GB', 'Monet Gold, Emerald Green',
       'Snapdragon 7s Gen 2, Dual Sony LYT-701 + LYT-600 Periscope, 5200mAh 80W',
       'Monet-inspired design with DSLR-level 3x Periscope portraits.', stock=10),
    _p('Realme 13 Pro 5G', 'Realme', 'Realme Number Series', 26999, 23999, '8GB, 12GB', '128GB, 256GB', 'Monet Gold, Monet Purple, Emerald Green',
       'Snapdragon 7s Gen 2, 6.7-inch 120Hz Curved AMOLED, 50MP Sony LYT-600 OIS, 5200mAh',
       'AI Ultra Clarity photography with curved 120Hz AMOLED display.', stock=12),
    _p('Realme Narzo 70 Turbo 5G', 'Realme', 'Realme Narzo Series', 16999, 14999, '6GB, 8GB, 12GB', '128GB, 256GB', 'Turbo Yellow, Turbo Green, Turbo Purple',
       'Dimensity 7300 Energy, Motorsport-inspired design, 120Hz OLED, 5000mAh 45W',
       '90fps gaming beast in budget with stainless steel VC cooling.', stock=18),
    _p('Realme P2 Pro 5G', 'Realme', 'Realme P Series', 21999, 19999, '8GB, 12GB', '128GB, 256GB, 512GB', 'Parrot Green, Eagle Grey',
       'Snapdragon 7s Gen 2, 120Hz Curved AMOLED, 50MP Sony LYT-600 OIS, 80W',
       'Fastest 80W charging curved AMOLED smartphone in its segment.', stock=15),
    _p('Realme P1 5G', 'Realme', 'Realme P Series', 15999, 14499, '6GB, 8GB', '128GB, 256GB', 'Phoenix Red, Peacock Green',
       'Dimensity 7050, 6.67-inch 120Hz AMOLED, 5000mAh 45W, IP54',
       'Smooth 120Hz AMOLED display and reliable 5G performance.', stock=16),

    # ================= REDMI =================
    _p('Redmi Note 14 Pro+ 5G', 'Redmi', 'Redmi Note 14 Series', 30999, 29999, '8GB, 12GB', '128GB, 256GB, 512GB', 'Titan Black, Spectre Blue, Phantom Purple',
       'Snapdragon 7s Gen 3, 6.67-inch 1.5K Curved AMOLED, 50MP Telephoto, 6200mAh 90W, IP68/69',
       'Toughest Redmi Note with 6200mAh Silicon-Carbon battery and IP68/69.', stock=14, featured=True, latest=True),
    _p('Redmi Note 14 Pro 5G', 'Redmi', 'Redmi Note 14 Series', 24999, 23999, '8GB', '128GB, 256GB', 'Ivy Green, Titan Black, Phantom Purple',
       'Dimensity 7300 Ultra, 6.67-inch 1.5K Curved AMOLED, 50MP Sony LYT-600, 5500mAh, IP68',
       'Gorilla Glass Victus 2 protection with IP68 water resistance.', stock=14, latest=True),
    _p('Redmi Note 14 5G', 'Redmi', 'Redmi Note 14 Series', 18999, 17999, '6GB, 8GB', '128GB, 256GB', 'Titan Black, Mystique White, Phantom Purple',
       'Dimensity 7025 Ultra, 6.67-inch 120Hz AMOLED, 50MP Sony LYT-600 OIS, 5110mAh 45W',
       'All-rounder 5G Note with Sony OIS camera and sleek 120Hz AMOLED.', stock=16, latest=True),
    _p('Redmi Note 13 Pro+ 5G', 'Redmi', 'Redmi Note 13 Series', 31999, 27999, '8GB, 12GB', '256GB, 512GB', 'Fusion Purple, Fusion Black, Fusion White',
       'Dimensity 7200 Ultra, 200MP OIS Camera, 1.5K Curved AMOLED, 120W HyperCharge, IP68',
       'Iconic 200MP camera smartphone with 19-minute 120W full charge.', stock=12, best_seller=True),
    _p('Redmi Note 13 Pro 5G', 'Redmi', 'Redmi Note 13 Series', 25999, 22999, '8GB, 12GB', '128GB, 256GB', 'Coral Purple, Arctic White, Midnight Black',
       'Snapdragon 7s Gen 2, 200MP OIS Camera, 1.5K 120Hz AMOLED, 5100mAh 67W',
       'Flagship-clarity 200MP sensor with razor-thin bezels.', stock=14),
    _p('Redmi Note 13 5G', 'Redmi', 'Redmi Note 13 Series', 17999, 15999, '6GB, 8GB, 12GB', '128GB, 256GB', 'Prism Gold, Arctic White, Stealth Black',
       'Dimensity 6080, 6.67-inch 120Hz AMOLED, 108MP Camera, 5000mAh 33W',
       'Slimmest Redmi Note with 108MP camera and 120Hz AMOLED.', stock=16),
    _p('Redmi 13 5G', 'Redmi', 'Redmi Series', 13999, 12999, '6GB, 8GB', '128GB', 'Hawaiian Blue, Orchid Pink, Black Diamond',
       'Snapdragon 4 Gen 2 AE, Crystal Glass Design, 108MP Pro Camera, 5030mAh 33W',
       'Dual-sided crystal glass 5G phone with 108MP camera.', stock=18),
    _p('Redmi A4 5G', 'Redmi', 'Redmi A Series', 9499, 8499, '4GB', '64GB, 128GB', 'Sparkle Purple, Starry Black',
       'Snapdragon 4s Gen 2, 6.88-inch 120Hz display, 50MP Camera, 5160mAh',
       'Most affordable 5G smartphone in India with Snapdragon 4s Gen 2.', stock=20),

    # ================= XIAOMI =================
    _p('Xiaomi 15', 'Xiaomi', 'Xiaomi Flagship', 69999, 64999, '12GB', '512GB', 'Black, White, Green',
       'Snapdragon 8 Elite, 6.36-inch 1.5K LTPO AMOLED, Triple 50MP Leica Summilux, 5240mAh 90W',
       'Compact Leica flagship powered by Snapdragon 8 Elite and HyperOS 2.', stock=6, featured=True, latest=True),
    _p('Xiaomi 14 Ultra', 'Xiaomi', 'Xiaomi Flagship', 99999, 94999, '16GB', '512GB', 'Black, White',
       'Snapdragon 8 Gen 3, Quad 50MP Leica 1-inch Variable Aperture, 2K LTPO AMOLED, 90W',
       'True camera flagship with Leica Summilux optics and 1-inch sensor.', stock=4),
    _p('Xiaomi 14', 'Xiaomi', 'Xiaomi Flagship', 69999, 54999, '12GB', '512GB', 'Jade Green, Classic White, Matte Black',
       'Snapdragon 8 Gen 3, 6.36-inch 1.5K LTPO AMOLED, Triple 50MP Leica Camera, 90W',
       'Palm-sized Leica powerhouse with flagship performance.', stock=8, best_seller=True),
    _p('Xiaomi 14 Civi', 'Xiaomi', 'Xiaomi Civi', 42999, 39999, '8GB, 12GB', '256GB, 512GB', 'Cruise Blue, Matcha Green, Shadow Black',
       'Snapdragon 8s Gen 3, Quad-Curved 1.5K AMOLED, 50MP Leica + Dual 32MP Selfie',
       'Cinematic Vision smartphone with dual 32MP front cameras and Leica optics.', stock=10),

    # ================= POCO =================
    _p('POCO X7 Pro 5G', 'POCO', 'POCO X Series', 27999, 26999, '8GB, 12GB', '256GB', 'Yellow, Obsidian Black, Nebula Green',
       'Dimensity 8400 Ultra, 6.67-inch 1.5K AMOLED, 6550mAh Silicon-Carbon, 90W, IP68/69',
       'Segment-shattering Dimensity 8400 Ultra & massive 6550mAh battery.', stock=12, latest=True),
    _p('POCO F6 5G', 'POCO', 'POCO F Series', 29999, 25999, '8GB, 12GB', '256GB, 512GB', 'Titanium, Black',
       'Snapdragon 8s Gen 3, 1.5K 120Hz AMOLED, 50MP Sony IMX882 OIS, 90W Turbo Charge',
       'Flagship-grade Snapdragon 8s Gen 3 gaming monster.', stock=12, best_seller=True),
    _p('POCO X6 Pro 5G', 'POCO', 'POCO X Series', 26999, 22999, '8GB, 12GB', '256GB, 512GB', 'POCO Yellow, Racing Grey, Spectre Black',
       'Dimensity 8300 Ultra, 1.5K Flow AMOLED, 64MP OIS, 67W Turbo Charge',
       'Extreme speed and sharp 1.5K AMOLED display for gamers.', stock=10),
    _p('POCO M6 Pro 5G', 'POCO', 'POCO M Series', 11999, 10499, '4GB, 6GB, 8GB', '128GB, 256GB', 'Power Black, Forest Green',
       'Snapdragon 4 Gen 2, 6.79-inch 90Hz FHD+, 50MP AI Dual Camera, 5000mAh',
       'Affordable glass-back 5G smartphone with Snapdragon 4 Gen 2.', stock=15),
    _p('POCO C75 5G', 'POCO', 'POCO C Series', 8499, 7999, '4GB', '64GB', 'Enchanted Green, Aqua Bliss, Silver Stardust',
       'Snapdragon 4s Gen 2, 6.88-inch 120Hz display, 50MP Sony Camera, 5160mAh',
       'Best entry-level 5G smartphone under ₹8,000.', stock=18),

    # ================= iQOO =================
    _p('iQOO 13 5G', 'iQOO', 'iQOO Flagship', 54999, 53999, '12GB, 16GB', '256GB, 512GB', 'Legend, Nardo Grey',
       'Snapdragon 8 Elite + Q2 Supercomputing Chip, 2K 144Hz LTPO AMOLED, 6000mAh 120W, IP69',
       'Ultimate esports flagship with Monster Halo light & 144fps gaming.', stock=8, featured=True, latest=True),
    _p('iQOO 12 5G', 'iQOO', 'iQOO Flagship', 52999, 47999, '12GB, 16GB', '256GB, 512GB', 'Legend, Alpha, Desert Red',
       'Snapdragon 8 Gen 3, 1.5K 144Hz LTPO AMOLED, 50MP + 64MP 3x Periscope, 120W',
       'BMW Motorsport inspired flagship with pro periscope zoom.', stock=7, best_seller=True),
    _p('iQOO Neo 9 Pro 5G', 'iQOO', 'iQOO Neo Series', 36999, 33999, '8GB, 12GB', '128GB, 256GB', 'Fiery Red, Conqueror Black',
       'Snapdragon 8 Gen 2, 1.5K 144Hz LTPO AMOLED, 50MP IMX920 OIS, 120W FlashCharge',
       'Dual-tone vegan leather gaming powerhouse with 120W fast charging.', stock=12),
    _p('iQOO Z9s Pro 5G', 'iQOO', 'iQOO Z Series', 24999, 23999, '8GB, 12GB', '128GB, 256GB', 'Luxe Marble, Flamboyant Orange',
       'Snapdragon 7 Gen 3, 120Hz 3D Curved AMOLED 4500nits, 50MP Sony IMX882 OIS, 5500mAh 80W',
       'Slimmest curved AMOLED phone with 5500mAh battery and 80W charging.', stock=14, latest=True),
    _p('iQOO Z9 5G', 'iQOO', 'iQOO Z Series', 19999, 17999, '8GB', '128GB, 256GB', 'Brushed Green, Graphene Blue',
       'Dimensity 7200, 120Hz AMOLED, 50MP Sony IMX882 OIS, 5000mAh 44W',
       'Fully loaded under ₹18k with Sony OIS camera and Dimensity 7200.', stock=15),

    # ================= MOTOROLA =================
    _p('Motorola Edge 50 Ultra', 'Motorola', 'Motorola Edge Series', 54999, 49999, '12GB', '512GB', 'Nordic Wood, Peach Fuzz, Forest Grey',
       'Snapdragon 8s Gen 3, 6.7-inch 144Hz pOLED, 50MP + 64MP 3x Telephoto, 125W TurboPower, IP68',
       'Real Nordic Wood finish with 125W wired + 50W wireless charging.', stock=6, latest=True),
    _p('Motorola Edge 50 Pro', 'Motorola', 'Motorola Edge Series', 35999, 29999, '8GB, 12GB', '256GB', 'Luxe Lavender, Moonlight Pearl, Black Beauty',
       'Snapdragon 7 Gen 3, 1.5K 144Hz Pantone Validated pOLED, 50MP AI Camera, 125W, IP68',
       'Pantone-validated display and camera with IP68 underwater protection.', stock=10, best_seller=True),
    _p('Motorola Edge 50 Fusion', 'Motorola', 'Motorola Edge Series', 22999, 21999, '8GB, 12GB', '128GB, 256GB', 'Marshmallow Blue, Hot Pink, Forest Blue',
       'Snapdragon 7s Gen 2, 144Hz Curved pOLED, 50MP Sony LYT-700C OIS, 68W, IP68',
       'Clean Hello UI with IP68 water resistance and 144Hz pOLED.', stock=14, best_seller=True),
    _p('Motorola Edge 50 Neo', 'Motorola', 'Motorola Edge Series', 23999, 21999, '8GB', '256GB', 'Poinciana, Lattè, Grisaille, Nautical Blue',
       'Dimensity 7300, 6.4-inch LTPO pOLED, 50MP + 10MP 3x Telephoto, IP68 + MIL-810H, 5 OS Updates',
       'Compact Pantone-curated smartphone with 3x telephoto and wireless charging.', stock=12, latest=True),
    _p('Motorola Razr 50 Ultra', 'Motorola', 'Motorola Razr Series', 94999, 84999, '12GB', '512GB', 'Midnight Blue, Spring Green, Peach Fuzz',
       'Snapdragon 8s Gen 3, 4.0-inch pOLED Cover Display + 6.9-inch 165Hz Inner, 50MP 2x Telephoto',
       'Largest edge-to-edge external flip screen with Moto AI.', stock=4),
    _p('Moto G85 5G', 'Motorola', 'Moto G Series', 17999, 16999, '8GB, 12GB', '128GB, 256GB', 'Cobalt Blue, Olive Green, Urban Grey',
       'Snapdragon 6s Gen 3, 6.67-inch 3D Curved pOLED 120Hz, 50MP Sony LYT-600 OIS, 5000mAh',
       '3D Curved pOLED segment disruptor with Gorilla Glass 5.', stock=16),
    _p('Moto G45 5G', 'Motorola', 'Moto G Series', 11999, 10999, '4GB, 8GB', '128GB', 'Brilliant Blue, Brilliant Green, Viva Magenta',
       'Snapdragon 6s Gen 3, Vegan Leather back, 120Hz display, 50MP Camera, 5000mAh',
       'Fastest budget 5G phone with Snapdragon 6s Gen 3 and vegan leather.', stock=18),

    # ================= GOOGLE PIXEL =================
    _p('Google Pixel 9 Pro XL', 'Google Pixel', 'Pixel 9 Series', 124999, 119999, '16GB', '256GB, 512GB', 'Obsidian, Porcelain, Hazel',
       'Google Tensor G4, 6.8-inch Super Actua LTPO, 50MP + 48MP 5x Pro Triple Camera, Gemini AI',
       'Ultimate Google AI flagship with 7 years of Pixel Drops and pro zoom.', stock=5, featured=True, latest=True),
    _p('Google Pixel 9 Pro', 'Google Pixel', 'Pixel 9 Series', 109999, 104999, '16GB', '256GB', 'Obsidian, Porcelain, Hazel, Rose Quartz',
       'Google Tensor G4, 6.3-inch Super Actua 120Hz OLED, Triple Pro Camera + 42MP Selfie',
       'Pro-level Pixel cameras and Gemini AI in a comfortable 6.3-inch size.', stock=6, latest=True),
    _p('Google Pixel 9', 'Google Pixel', 'Pixel 9 Series', 79999, 74999, '12GB', '256GB', 'Peony, Wintergreen, Obsidian, Porcelain',
       'Google Tensor G4, 6.3-inch Actua OLED, 50MP Main + 48MP Ultrawide, Add Me AI',
       'Sleek redesigned Pixel 9 with Gemini Live and Tensor G4.', stock=8, latest=True),
    _p('Google Pixel 8a', 'Google Pixel', 'Pixel A Series', 52999, 39999, '8GB', '128GB, 256GB', 'Aloe, Bay, Obsidian, Porcelain',
       'Google Tensor G3, 6.1-inch 120Hz Actua OLED, 64MP Camera, Best Take & Audio Magic Eraser',
       'Flagship Pixel AI photography at an accessible price.', stock=10, best_seller=True),
    _p('Google Pixel 8', 'Google Pixel', 'Pixel 8 Series', 75999, 49999, '8GB', '128GB, 256GB', 'Hazel, Obsidian, Rose',
       'Google Tensor G3, 6.2-inch Actua 120Hz OLED, 50MP Octa PD Camera, IP68',
       'Pure Android experience with computational photography excellence.', stock=7),

    # ================= NOTHING =================
    _p('Nothing Phone (2)', 'Nothing', 'Nothing Phone', 44999, 36999, '12GB', '256GB, 512GB', 'Dark Grey, White',
       'Snapdragon 8+ Gen 1, Glyph Interface, 6.7-inch LTPO AMOLED, Dual 50MP Sony IMX890',
       'Iconic transparent back with Glyph lights and clean Nothing OS.', stock=8, best_seller=True),
    _p('Nothing Phone (2a) Plus', 'Nothing', 'Nothing Phone', 27999, 25999, '8GB, 12GB', '256GB', 'Metallic Grey, Black',
       'Dimensity 7350 Pro, 50MP Triple Camera Setup (50MP Selfie), Glyph Interface, 50W',
       'Upgraded 50MP front camera and metallic finish with Glyph interface.', stock=10, latest=True),
    _p('Nothing Phone (2a)', 'Nothing', 'Nothing Phone', 23999, 21999, '8GB, 12GB', '128GB, 256GB', 'Black, Milk, Blue',
       'Dimensity 7200 Pro, 6.7-inch Flexible AMOLED 120Hz, Dual 50MP OIS, 5000mAh',
       'Clean bloat-free Nothing OS with signature Glyph design.', stock=14),
    _p('CMF Phone 1', 'Nothing', 'CMF by Nothing', 15999, 14999, '6GB, 8GB', '128GB', 'Black, Orange, Light Green, Blue',
       'Dimensity 7300, Interchangeable Back Cover, 6.67-inch 120Hz sAMOLED, 50MP Sony',
       'Modular customizable design with smooth 120Hz AMOLED display.', stock=15),

    # ================= INFINIX =================
    _p('Infinix GT 20 Pro 5G', 'Infinix', 'Infinix GT Series', 24999, 22999, '8GB, 12GB', '256GB', 'Mecha Blue, Mecha Orange, Mecha Silver',
       'Dimensity 8200 Ultimate, Dedicated Pixelworks X5 Turbo Gaming Chip, 144Hz AMOLED, 108MP OIS',
       'Cyber Mecha RGB gaming phone built for 90fps BGMI & esports.', stock=12, latest=True),
    _p('Infinix Note 40 Pro+ 5G', 'Infinix', 'Infinix Note Series', 24999, 21999, '12GB', '256GB', 'Obsidian Black, Vintage Green',
       'Dimensity 7020, 100W All-Round FastCharge 2.0 + 20W MagCharge, 120Hz Curved AMOLED, 108MP OIS',
       'Magnetic wireless charging and curved AMOLED with JBL speakers.', stock=10),
    _p('Infinix Zero 40 5G', 'Infinix', 'Infinix Zero Series', 27999, 25999, '12GB', '256GB, 512GB', 'Violet Garden, Moving Titanium, Rock Black',
       'Dimensity 8200 Ultimate, 144Hz Curved AMOLED, 108MP OIS + 50MP 4K60 Selfie, GoPro Mode',
       'Vlogging powerhouse with 4K 60fps front & rear recording.', stock=8, latest=True),
    _p('Infinix Hot 50 5G', 'Infinix', 'Infinix Hot Series', 10999, 9999, '4GB, 8GB', '128GB', 'Vibrant Blue, Sleek Black, Sage Green, Dreamy Purple',
       'Dimensity 6300, Slimmest 7.8mm 5G phone, 120Hz display, 48MP Sony IMX582, 5000mAh',
       'Ultra-slim budget 5G smartphone with TUV 5-year fluency certification.', stock=16),

    # ================= TECNO =================
    _p('Tecno Phantom V Fold2 5G', 'Tecno', 'Tecno Phantom', 79999, 77999, '12GB', '512GB', 'Karst Green, Rippling Blue',
       'Dimensity 9000+, 7.85-inch 2K+ Foldable AMOLED, Triple 50MP Cameras, 5750mAh 70W',
       'Most value-packed book-style 5G foldable with massive 5750mAh battery.', stock=4, latest=True),
    _p('Tecno Camon 30 Premier 5G', 'Tecno', 'Tecno Camon', 39999, 36999, '12GB', '512GB', 'Alps Snowy Silver, Hawaii Lava Black',
       'Dimensity 8200 Ultimate, Triple 50MP Periscope Camera + Sony PolarAce, 1.5K LTPO AMOLED',
       'Rangefinder-inspired camera phone with 60x hybrid zoom.', stock=6),
    _p('Tecno Pova 6 Pro 5G', 'Tecno', 'Tecno Pova', 19999, 17999, '8GB, 12GB', '256GB', 'Comet Green, Meteorite Grey',
       'Dimensity 6080, 6000mAh Battery + 70W Ultra Charge, Dynamic-Light Effect, 108MP Camera',
       'Futuristic gaming design with 6000mAh battery and Arc Interface LEDs.', stock=12),
    _p('Tecno Spark 30C 5G', 'Tecno', 'Tecno Spark', 10499, 9999, '4GB', '64GB, 128GB', 'Midnight Shadow, Aurora Cloud, Azure Sky',
       'Dimensity 6300, 120Hz Display, 48MP Sony IMX582, 5000mAh, IP54',
       'Affordable 5G phone with infrared remote and 4+ years lag-free promise.', stock=15),

    # ================= LAVA =================
    _p('Lava Agni 3 5G', 'Lava', 'Lava Agni', 22999, 20999, '8GB', '128GB, 256GB', 'Heather Glass, Pristine Glass',
       'Dimensity 7300X, Dual AMOLED Display (1.74-inch Rear Mini Screen), 50MP OIS + 3x Telephoto, 66W',
       'India’s innovative dual-screen 5G smartphone with clean bloat-free Android.', stock=10, latest=True),
    _p('Lava Blaze X 5G', 'Lava', 'Lava Blaze', 15999, 14999, '4GB, 6GB, 8GB', '128GB', 'Starlight Purple, Titanium Grey',
       'Dimensity 6300, 6.67-inch 120Hz Curved AMOLED, 64MP Sony Camera, 5000mAh 33W',
       'Curved AMOLED 5G Made-in-India smartphone with clean stock Android.', stock=12),
    _p('Lava Blaze Curve 5G', 'Lava', 'Lava Blaze', 17999, 16499, '8GB', '128GB, 256GB', 'Iron Glass, Viridian Glass',
       'Dimensity 7050, 6.67-inch 120Hz Curved AMOLED, 64MP Sony Sensor, Stereo Speakers',
       'Sleek curved glass design with flagship-like visuals and zero ads.', stock=10),
]


def _brand_palette(brand):
    b = (brand or '').lower()
    if 'iphone' in b or 'apple' in b:
        return ('#4f46e5', '#a855f7', '#1e1b4b', 'APPLE')
    if 'samsung' in b:
        return ('#2563eb', '#06b6d4', '#0f172a', 'SAMSUNG')
    if 'oneplus' in b:
        return ('#dc2626', '#f97316', '#1f0b0b', 'ONEPLUS')
    if 'vivo' in b:
        return ('#0284c7', '#38bdf8', '#082f49', 'VIVO')
    if 'oppo' in b:
        return ('#059669', '#34d399', '#022c22', 'OPPO')
    if 'realme' in b:
        return ('#ca8a04', '#facc15', '#1c1917', 'REALME')
    if 'redmi' in b or 'xiaomi' in b:
        return ('#ea580c', '#fb923c', '#1c1008', 'XIAOMI' if 'xiaomi' in b else 'REDMI')
    if 'poco' in b:
        return ('#eab308', '#fde047', '#18181b', 'POCO')
    if 'iqoo' in b:
        return ('#d97706', '#fbbf24', '#18130a', 'iQOO')
    if 'motorola' in b:
        return ('#7c3aed', '#c084fc', '#1a1033', 'MOTO')
    if 'pixel' in b or 'google' in b:
        return ('#16a34a', '#60a5fa', '#0b1c15', 'PIXEL')
    if 'nothing' in b:
        return ('#52525b', '#e4e4e7', '#09090b', 'NOTHING')
    if 'infinix' in b:
        return ('#0891b2', '#22d3ee', '#082026', 'INFINIX')
    if 'tecno' in b:
        return ('#1d4ed8', '#60a5fa', '#0a142d', 'TECNO')
    if 'lava' in b:
        return ('#db2777', '#f472b6', '#250a18', 'LAVA')
    return ('#6366f1', '#8b5cf6', '#111827', (brand or 'PHONE').upper()[:10])


def generate_phone_svg(name, brand, storage='', colour=''):
    c1, c2, bg_dark, brand_tag = _brand_palette(brand)
    safe_name = html.escape((name or 'Smartphone')[:26])
    safe_brand = html.escape(brand_tag)
    first_storage = (storage or '').split(',')[0].strip()
    safe_sub = html.escape(first_storage or '5G Smartphone')
    is_iphone = 'iphone' in (brand or '').lower() or 'iphone' in (name or '').lower()
    is_samsung = 'samsung' in (brand or '').lower()
    is_oneplus = 'oneplus' in (brand or '').lower()

    if is_iphone:
        camera_svg = '''
        <rect x="132" y="64" width="46" height="46" rx="12" fill="#18181b" stroke="rgba(255,255,255,0.22)" stroke-width="1.5"/>
        <circle cx="145" cy="77" r="7.5" fill="#09090b" stroke="#52525b" stroke-width="1.5"/>
        <circle cx="145" cy="77" r="3" fill="#312e81"/>
        <circle cx="145" cy="97" r="7.5" fill="#09090b" stroke="#52525b" stroke-width="1.5"/>
        <circle cx="145" cy="97" r="3" fill="#312e81"/>
        <circle cx="165" cy="87" r="7.5" fill="#09090b" stroke="#52525b" stroke-width="1.5"/>
        <circle cx="165" cy="87" r="3" fill="#312e81"/>
        '''
        notch_svg = '<rect x="176" y="56" width="48" height="12" rx="6" fill="#050505"/>'
    elif is_samsung:
        camera_svg = '''
        <circle cx="144" cy="72" r="7.5" fill="#09090b" stroke="#64748b" stroke-width="1.5"/>
        <circle cx="144" cy="91" r="7.5" fill="#09090b" stroke="#64748b" stroke-width="1.5"/>
        <circle cx="144" cy="110" r="7.5" fill="#09090b" stroke="#64748b" stroke-width="1.5"/>
        <circle cx="161" cy="81" r="5" fill="#09090b" stroke="#64748b" stroke-width="1.2"/>
        '''
        notch_svg = '<circle cx="200" cy="61" r="3.5" fill="#050505"/>'
    elif is_oneplus:
        camera_svg = '''
        <circle cx="155" cy="87" r="22" fill="#111827" stroke="rgba(255,255,255,0.25)" stroke-width="1.5"/>
        <circle cx="147" cy="79" r="6" fill="#050505" stroke="#52525b"/>
        <circle cx="163" cy="79" r="6" fill="#050505" stroke="#52525b"/>
        <circle cx="147" cy="95" r="6" fill="#050505" stroke="#52525b"/>
        <circle cx="163" cy="95" r="6" fill="#050505" stroke="#52525b"/>
        '''
        notch_svg = '<circle cx="200" cy="61" r="3.5" fill="#050505"/>'
    else:
        camera_svg = '''
        <rect x="132" y="64" width="38" height="54" rx="11" fill="#111827" stroke="rgba(255,255,255,0.2)" stroke-width="1.5"/>
        <circle cx="151" cy="79" r="8" fill="#050505" stroke="#52525b" stroke-width="1.5"/>
        <circle cx="151" cy="101" r="8" fill="#050505" stroke="#52525b" stroke-width="1.5"/>
        '''
        notch_svg = '<circle cx="200" cy="61" r="3.5" fill="#050505"/>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0f172a"/>
      <stop offset="50%" stop-color="{bg_dark}"/>
      <stop offset="100%" stop-color="#09090b"/>
    </linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c1}"/>
      <stop offset="100%" stop-color="{c2}"/>
    </linearGradient>
    <linearGradient id="screen" x1="0" y1="0" x2="0.8" y2="1">
      <stop offset="0%" stop-color="{c1}" stop-opacity="0.9"/>
      <stop offset="55%" stop-color="{c2}" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#09090b" stop-opacity="0.95"/>
    </linearGradient>
  </defs>
  <rect width="400" height="400" rx="24" fill="url(#bg)"/>
  <circle cx="200" cy="175" r="125" fill="url(#accent)" opacity="0.16"/>
  <!-- Back Phone Silhouette -->
  <rect x="118" y="48" width="136" height="256" rx="24" fill="#18181b" stroke="rgba(255,255,255,0.18)" stroke-width="2"/>
  {camera_svg}
  <!-- Front Phone Body -->
  <rect x="148" y="42" width="142" height="268" rx="26" fill="#09090b" stroke="rgba(255,255,255,0.32)" stroke-width="2.5"/>
  <rect x="155" y="49" width="128" height="254" rx="20" fill="url(#screen)"/>
  {notch_svg}
  <text x="219" y="160" text-anchor="middle" fill="#ffffff" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="13" font-weight="700" letter-spacing="2" opacity="0.9">{safe_brand}</text>
  <text x="219" y="185" text-anchor="middle" fill="#e2e8f0" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="11" font-weight="500">{safe_sub}</text>
  <rect x="194" y="294" width="50" height="4" rx="2" fill="rgba(255,255,255,0.5)"/>
  <!-- Bottom Model Label -->
  <text x="200" y="348" text-anchor="middle" fill="#ffffff" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="17" font-weight="700">{safe_name}</text>
  <text x="200" y="370" text-anchor="middle" fill="#94a3b8" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="12" font-weight="500">iPHONE HOUSE • SURATGARH</text>
</svg>'''
