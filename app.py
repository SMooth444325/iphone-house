from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash, Response
from flask_sqlalchemy import SQLAlchemy
from flask_session import Session
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from functools import wraps
from datetime import datetime, timedelta
import os
import re
import time
import unicodedata
import uuid
import requests
from dotenv import load_dotenv
import json

from catalog_data import (
    DEFAULT_SETTINGS,
    DEFAULT_BRANDS,
    DEFAULT_PRODUCTS,
    DEFAULT_REVIEWS,
    generate_phone_svg,
)

load_dotenv()

app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'iphone-house-secret-key-2026-suratgarh')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///iphone_house.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SESSION_TYPE'] = 'filesystem'
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB upload limit

UPLOAD_FOLDER = os.path.join(app.root_path, 'static', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
ALLOWED_IMAGE_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp', 'gif', 'svg'}

MAX_ACTIVE_PINS = 3
INITIAL_MASTER_PIN = '592741'

db = SQLAlchemy(app)
Session(app)


# Custom template filters
@app.template_filter('from_json')
def from_json_filter(s):
    try:
        return json.loads(s) if s else []
    except Exception:
        return []


@app.template_filter('split_csv')
def split_csv_filter(s):
    if not s:
        return []
    return [part.strip() for part in str(s).split(',') if part.strip()]


@app.template_filter('discount_percent')
def discount_percent_filter(product):
    try:
        orig = float(product.original_price or 0)
        sell = float(product.selling_price or 0)
        if orig > sell and orig > 0:
            return int(round(((orig - sell) / orig) * 100))
        return 0
    except Exception:
        return 0


# WhatsApp Configuration
WHATSAPP_API_URL = os.getenv('WHATSAPP_API_URL', 'https://graph.facebook.com/v18.0')
WHATSAPP_PHONE_ID = os.getenv('WHATSAPP_PHONE_ID', '')
WHATSAPP_ACCESS_TOKEN = os.getenv('WHATSAPP_ACCESS_TOKEN', '')


# Database Models
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    brand = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    original_price = db.Column(db.Float, nullable=False)
    selling_price = db.Column(db.Float, nullable=False)
    discount = db.Column(db.Float, default=0)
    ram = db.Column(db.String(50))
    storage = db.Column(db.String(150))
    colour = db.Column(db.String(200))
    specifications = db.Column(db.Text)
    description = db.Column(db.Text)
    stock = db.Column(db.Integer, default=0)
    condition = db.Column(db.String(50), default='New')
    warranty = db.Column(db.String(200))
    images = db.Column(db.Text)  # JSON array of image URLs
    is_featured = db.Column(db.Boolean, default=False)
    is_best_seller = db.Column(db.Boolean, default=False)
    is_latest = db.Column(db.Boolean, default=False)
    is_demo = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Brand(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    slug = db.Column(db.String(120), unique=True, nullable=False)
    display_name = db.Column(db.String(120), nullable=False)
    tagline = db.Column(db.String(250), default='')
    emoji = db.Column(db.String(20), default='📱')
    accent_color = db.Column(db.String(20), default='#6366f1')
    sort_order = db.Column(db.Integer, default=10)
    show_on_home = db.Column(db.Boolean, default=True)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class SiteSetting(db.Model):
    key = db.Column(db.String(100), primary_key=True)
    value = db.Column(db.Text, default='')
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Review(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String(120), nullable=False)
    initials = db.Column(db.String(8), nullable=False)
    rating = db.Column(db.Integer, default=5)
    comment = db.Column(db.Text, nullable=False)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class AdminPin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    label = db.Column(db.String(80), nullable=False)
    pin_hash = db.Column(db.String(255), nullable=False)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_used_at = db.Column(db.DateTime, nullable=True)


class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.String(50), unique=True, nullable=False)
    full_name = db.Column(db.String(200), nullable=False)
    mobile_number = db.Column(db.String(20), nullable=False)
    whatsapp_number = db.Column(db.String(20), nullable=False)
    address = db.Column(db.Text, nullable=False)
    city = db.Column(db.String(100), nullable=False)
    state = db.Column(db.String(100), nullable=False)
    pin_code = db.Column(db.String(10), nullable=False)
    product_name = db.Column(db.String(200), nullable=False)
    selected_storage = db.Column(db.String(50))
    selected_colour = db.Column(db.String(100))
    quantity = db.Column(db.Integer, default=1)
    total_price = db.Column(db.Float, nullable=False)
    payment_method = db.Column(db.String(50), nullable=False)
    additional_instructions = db.Column(db.Text)
    order_items = db.Column(db.Text)
    status = db.Column(db.String(50), default='Pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(200), nullable=False)
    mobile_number = db.Column(db.String(20), unique=True, nullable=False)
    whatsapp_number = db.Column(db.String(20))
    email = db.Column(db.String(200))
    address = db.Column(db.Text)
    city = db.Column(db.String(100))
    state = db.Column(db.String(100))
    pin_code = db.Column(db.String(10))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


# Helper Functions
def slugify(text):
    return re.sub(r'[^a-z0-9]+', '-', (text or '').lower()).strip('-') or 'brand'


def get_site_settings():
    settings = dict(DEFAULT_SETTINGS)
    try:
        rows = SiteSetting.query.all()
        for row in rows:
            settings[row.key] = row.value
    except Exception:
        pass
    return settings


def set_setting(key, value):
    row = SiteSetting.query.get(key)
    if row:
        row.value = value
    else:
        row = SiteSetting(key=key, value=value)
        db.session.add(row)


def get_active_brands():
    try:
        return Brand.query.filter_by(is_active=True).order_by(Brand.sort_order.asc(), Brand.name.asc()).all()
    except Exception:
        return []


def get_whatsapp_contacts(settings=None):
    s = settings or get_site_settings()
    contacts = []
    if s.get('contact_1_phone'):
        contacts.append({'name': s.get('contact_1_name', 'Sahil Angii'), 'phone': s.get('contact_1_phone')})
    if s.get('contact_2_phone'):
        contacts.append({'name': s.get('contact_2_name', 'Avi Angi'), 'phone': s.get('contact_2_phone')})
    return contacts


def get_cart():
    return session.get('cart', [])


def save_cart(cart):
    session['cart'] = cart
    session.modified = True


def add_to_cart(product_id, quantity=1, storage=None, colour=None):
    cart = get_cart()
    product = Product.query.get(product_id)
    if not product:
        return False

    for item in cart:
        if item['product_id'] == product_id and item.get('storage') == storage and item.get('colour') == colour:
            item['quantity'] += quantity
            save_cart(cart)
            return True

    images = json.loads(product.images) if product.images else []
    img = images[0] if images else url_for('phone_art', product_id=product.id)

    cart.append({
        'product_id': product_id,
        'name': product.name,
        'brand': product.brand,
        'price': product.selling_price,
        'original_price': product.original_price,
        'quantity': quantity,
        'storage': storage,
        'colour': colour,
        'image': img,
    })
    save_cart(cart)
    return True


def remove_from_cart(product_id, storage=None, colour=None):
    cart = get_cart()
    cart = [
        item for item in cart
        if not (item['product_id'] == product_id and item.get('storage') == storage and item.get('colour') == colour)
    ]
    save_cart(cart)


def update_cart_quantity(product_id, quantity, storage=None, colour=None):
    cart = get_cart()
    for item in cart:
        if item['product_id'] == product_id and item.get('storage') == storage and item.get('colour') == colour:
            if quantity <= 0:
                remove_from_cart(product_id, storage, colour)
            else:
                item['quantity'] = quantity
            save_cart(cart)
            return True
    return False


def get_cart_total():
    cart = get_cart()
    total = sum(item['price'] * item['quantity'] for item in cart)
    discount = sum(max(0, item['original_price'] - item['price']) * item['quantity'] for item in cart)
    return total, discount


def generate_order_id():
    import random
    import string
    return 'IPH' + ''.join(random.choices(string.digits, k=8))


def parse_images_from_form(form_req, files_req=None):
    raw_lines = []
    for entry in form_req.getlist('images'):
        for line in entry.replace(',', '\n').splitlines():
            cleaned = line.strip()
            if cleaned:
                raw_lines.append(cleaned)

    if files_req:
        uploaded_files = files_req.getlist('image_files')
        for f in uploaded_files:
            if f and f.filename:
                ext = f.filename.rsplit('.', 1)[-1].lower() if '.' in f.filename else ''
                if ext in ALLOWED_IMAGE_EXTENSIONS:
                    safe_name = secure_filename(f.filename)
                    unique_name = f"{uuid.uuid4().hex[:10]}_{safe_name}"
                    save_path = os.path.join(UPLOAD_FOLDER, unique_name)
                    f.save(save_path)
                    raw_lines.append(f"/static/uploads/{unique_name}")

    # Deduplicate preserving order
    seen = set()
    result = []
    for item in raw_lines:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def send_whatsapp_notification(order, cart_items):
    try:
        if not WHATSAPP_ACCESS_TOKEN or not WHATSAPP_PHONE_ID:
            return False

        message = f"""📱 *NEW ORDER - iPHONE HOUSE*

🆔 *Order ID:* {order.order_id}
👤 *Customer:* {order.full_name}
📞 *Mobile:* {order.mobile_number}
💬 *WhatsApp:* {order.whatsapp_number}

📍 *Address:*
{order.address}
{order.city}, {order.state} - {order.pin_code}

📦 *Order Details:*
"""
        for item in cart_items:
            message += f"""
• {item['name']} ({item['brand']})
  Storage: {item.get('storage', 'N/A')}
  Colour: {item.get('colour', 'N/A')}
  Qty: {item['quantity']}
  Price: ₹{item['price']}"""

        message += f"""

💰 *Total Amount:* ₹{order.total_price}
💳 *Payment Method:* {order.payment_method}

📝 *Instructions:* {order.additional_instructions or 'None'}

📅 *Order Date:* {order.created_at.strftime('%Y-%m-%d %H:%M')}
"""
        for contact in get_whatsapp_contacts():
            headers = {
                'Authorization': f'Bearer {WHATSAPP_ACCESS_TOKEN}',
                'Content-Type': 'application/json',
            }
            payload = {
                'messaging_product': 'whatsapp',
                'to': contact['phone'],
                'type': 'text',
                'text': {'body': message},
            }
            try:
                requests.post(
                    f'{WHATSAPP_API_URL}/{WHATSAPP_PHONE_ID}/messages',
                    headers=headers,
                    json=payload,
                    timeout=10,
                )
            except Exception as e:
                print(f"Error sending WhatsApp to {contact['name']}: {str(e)}")
        return True
    except Exception as e:
        print(f"WhatsApp notification error: {str(e)}")
        return False


# Global Context Processor (Prevents UndefinedError across ALL routes/templates)
@app.context_processor
def inject_globals():
    site = get_site_settings()
    return {
        'cart_count': len(get_cart()),
        'site': site,
        'nav_brands': get_active_brands(),
        'admin_authenticated': bool(session.get('admin_authenticated')),
        'WHATSAPP_ACCESS_TOKEN': WHATSAPP_ACCESS_TOKEN,
    }


# Admin Authentication Decorator
def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get('admin_authenticated'):
            if request.path.startswith('/admin/api/') or request.is_json:
                return jsonify({'success': False, 'error': 'Admin PIN required'}), 401
            return redirect(url_for('admin_login', next=request.path))
        pin_id = session.get('admin_pin_id')
        if pin_id:
            pin_obj = AdminPin.query.get(pin_id)
            if not pin_obj or not pin_obj.is_active:
                session.pop('admin_authenticated', None)
                session.pop('admin_pin_id', None)
                flash('Your active PIN was revoked or disabled. Please sign in again.', 'error')
                return redirect(url_for('admin_login'))
        return fn(*args, **kwargs)
    return wrapper


# Storefront Routes
@app.route('/phone-art/<int:product_id>.svg')
def phone_art(product_id):
    product = Product.query.get_or_404(product_id)
    svg = generate_phone_svg(product.name, product.brand, product.storage or '', product.colour or '')
    return Response(svg, mimetype='image/svg+xml', headers={'Cache-Control': 'public, max-age=3600'})


@app.route('/')
def index():
    featured_products = Product.query.filter_by(is_featured=True, is_demo=False).order_by(Product.id.desc()).limit(8).all()
    latest_products = Product.query.filter_by(is_latest=True, is_demo=False).order_by(Product.id.desc()).limit(8).all()
    best_sellers = Product.query.filter_by(is_best_seller=True, is_demo=False).order_by(Product.id.desc()).limit(8).all()

    iphone_products = Product.query.filter_by(brand='Apple iPhone', is_demo=False).order_by(Product.id.asc()).all()

    brands = Brand.query.filter_by(is_active=True).order_by(Brand.sort_order.asc(), Brand.name.asc()).all()

    # Build per-brand counts & brand sections (every brand gets its own dedicated section)
    brand_cards = []
    brand_sections = []
    for b in brands:
        count = Product.query.filter_by(brand=b.name, is_demo=False).count()
        brand_cards.append({'brand': b, 'count': count})
        if b.show_on_home and b.name != 'Apple iPhone':
            b_products = Product.query.filter_by(brand=b.name, is_demo=False).order_by(
                Product.is_featured.desc(), Product.is_latest.desc(), Product.id.asc()
            ).all()
            if b_products or count == 0:
                brand_sections.append({
                    'brand': b,
                    'products': b_products[:8],
                    'total_count': count,
                })

    reviews = Review.query.filter_by(is_active=True).order_by(Review.id.desc()).all()

    return render_template(
        'index.html',
        featured_products=featured_products,
        latest_products=latest_products,
        best_sellers=best_sellers,
        iphone_products=iphone_products,
        brand_cards=brand_cards,
        brand_sections=brand_sections,
        reviews=reviews,
    )


@app.route('/shop')
def shop():
    page = request.args.get('page', 1, type=int)
    per_page = 16

    brand = request.args.get('brand', '').strip()
    condition = request.args.get('condition', '').strip()
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    storage = request.args.get('storage', '').strip()
    sort_by = request.args.get('sort_by', '').strip()
    search = request.args.get('search', '').strip()

    query = Product.query.filter_by(is_demo=False)

    if brand:
        query = query.filter_by(brand=brand)
    if condition:
        query = query.filter_by(condition=condition)
    if min_price is not None:
        query = query.filter(Product.selling_price >= min_price)
    if max_price is not None:
        query = query.filter(Product.selling_price <= max_price)
    if storage:
        query = query.filter(Product.storage.contains(storage))
    if search:
        query = query.filter(
            Product.name.ilike(f'%{search}%') |
            Product.brand.ilike(f'%{search}%') |
            Product.category.ilike(f'%{search}%')
        )

    if sort_by == 'price_low':
        query = query.order_by(Product.selling_price.asc())
    elif sort_by == 'price_high':
        query = query.order_by(Product.selling_price.desc())
    elif sort_by == 'name':
        query = query.order_by(Product.name.asc())
    else:
        query = query.order_by(Product.is_latest.desc(), Product.id.asc())

    products = query.paginate(page=page, per_page=per_page, error_out=False)

    active_brands = get_active_brands()
    brand_names = [b.name for b in active_brands]
    db_brands = [b[0] for b in db.session.query(Product.brand).filter_by(is_demo=False).distinct().all()]
    for db_b in db_brands:
        if db_b and db_b not in brand_names:
            brand_names.append(db_b)

    return render_template(
        'shop.html',
        products=products,
        brands=brand_names,
        brand_objects=active_brands,
        current_brand=brand,
        current_condition=condition,
        current_min_price=min_price,
        current_max_price=max_price,
        current_storage=storage,
        current_sort=sort_by,
        current_search=search,
    )


@app.route('/product/<int:product_id>')
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    related_products = Product.query.filter(
        Product.brand == product.brand,
        Product.id != product_id,
        Product.is_demo == False
    ).limit(4).all()

    return render_template(
        'product.html',
        product=product,
        related_products=related_products,
    )


@app.route('/cart')
def cart():
    cart_items = get_cart()
    total, discount = get_cart_total()
    return render_template('cart.html', cart=cart_items, total=total, discount=discount)


@app.route('/api/cart/add', methods=['POST'])
def api_add_to_cart():
    data = request.json or {}
    product_id = data.get('product_id')
    quantity = int(data.get('quantity', 1))
    storage = data.get('storage')
    colour = data.get('colour')

    if add_to_cart(product_id, quantity, storage, colour):
        return jsonify({'success': True, 'cart_count': len(get_cart())})
    return jsonify({'success': False, 'error': 'Product not found'}), 404


@app.route('/api/cart/remove', methods=['POST'])
def api_remove_from_cart():
    data = request.json or {}
    remove_from_cart(data.get('product_id'), data.get('storage'), data.get('colour'))
    return jsonify({'success': True, 'cart_count': len(get_cart())})


@app.route('/api/cart/update', methods=['POST'])
def api_update_cart():
    data = request.json or {}
    update_cart_quantity(
        data.get('product_id'),
        int(data.get('quantity', 1)),
        data.get('storage'),
        data.get('colour'),
    )
    total, discount = get_cart_total()
    return jsonify({
        'success': True,
        'cart_count': len(get_cart()),
        'total': total,
        'discount': discount,
    })


@app.route('/checkout')
def checkout():
    cart_items = get_cart()
    if not cart_items:
        return redirect(url_for('cart'))
    total, discount = get_cart_total()
    return render_template('checkout.html', cart=cart_items, total=total, discount=discount)


@app.route('/checkout', methods=['POST'])
def process_checkout():
    cart_items = get_cart()
    if not cart_items:
        flash('Your cart is empty', 'error')
        return redirect(url_for('cart'))

    order_id = generate_order_id()
    total, _ = get_cart_total()

    order = Order(
        order_id=order_id,
        full_name=request.form.get('full_name'),
        mobile_number=request.form.get('mobile_number'),
        whatsapp_number=request.form.get('whatsapp_number'),
        address=request.form.get('address'),
        city=request.form.get('city'),
        state=request.form.get('state'),
        pin_code=request.form.get('pin_code'),
        product_name=cart_items[0]['name'] if len(cart_items) == 1 else f'{len(cart_items)} items',
        selected_storage=request.form.get('storage') or cart_items[0].get('storage'),
        selected_colour=request.form.get('colour') or cart_items[0].get('colour'),
        quantity=sum(item['quantity'] for item in cart_items),
        total_price=total,
        payment_method=request.form.get('payment_method'),
        additional_instructions=request.form.get('additional_instructions'),
        order_items=json.dumps(cart_items),
    )

    db.session.add(order)
    db.session.commit()

    send_whatsapp_notification(order, cart_items)
    session['cart'] = []
    session.modified = True

    return redirect(url_for('order_confirmation', order_id=order_id))


@app.route('/order/<order_id>')
def order_confirmation(order_id):
    order = Order.query.filter_by(order_id=order_id).first_or_404()
    return render_template('order_confirmation.html', order=order)


@app.route('/api/search')
def api_search():
    query = request.args.get('q', '').strip()
    products = Product.query.filter(
        (Product.name.ilike(f'%{query}%') | Product.brand.ilike(f'%{query}%')),
        Product.is_demo == False
    ).limit(10).all()

    results = []
    for product in products:
        images = json.loads(product.images) if product.images else []
        results.append({
            'id': product.id,
            'name': product.name,
            'brand': product.brand,
            'price': product.selling_price,
            'image': images[0] if images else url_for('phone_art', product_id=product.id),
        })

    return jsonify({'results': results})


# ================= ADMIN AUTH ROUTES (PIN LOCK) =================
def normalize_pin_input(raw_pin):
    """Normalize mobile/keyboard PIN input: strip spaces/invisible chars and map regional digits to ASCII."""
    cleaned = re.sub(r'[\s\u200b\u200c\u200d\ufeff\u00a0]+', '', raw_pin or '')
    out = []
    for ch in cleaned:
        if ch.isdigit():
            try:
                out.append(str(unicodedata.digit(ch)))
            except Exception:
                out.append(ch)
        else:
            out.append(ch)
    return ''.join(out)


@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if session.get('admin_authenticated'):
        return redirect(url_for('admin'))

    now = time.time()
    lock_until = session.get('pin_lock_until', 0)
    if request.method == 'POST':
        if lock_until > now:
            remaining = int(lock_until - now)
            flash(f'Too many failed PIN attempts. Try again in {remaining}s.', 'error')
            return render_template('admin_login.html')

        entered_pin = normalize_pin_input(request.form.get('pin'))
        active_pins = AdminPin.query.filter_by(is_active=True).all()
        matched_pin = None
        for p in active_pins:
            if check_password_hash(p.pin_hash, entered_pin):
                matched_pin = p
                break

        if matched_pin:
            session.pop('pin_fail_count', None)
            session.pop('pin_lock_until', None)
            session['admin_authenticated'] = True
            session['admin_pin_id'] = matched_pin.id
            session['admin_pin_label'] = matched_pin.label
            session.modified = True
            matched_pin.last_used_at = datetime.utcnow()
            db.session.commit()
            next_url = request.args.get('next')
            if next_url and next_url.startswith('/admin'):
                return redirect(next_url)
            return redirect(url_for('admin'))
        else:
            fails = session.get('pin_fail_count', 0) + 1
            session['pin_fail_count'] = fails
            if fails >= 5:
                session['pin_lock_until'] = now + 60
                session['pin_fail_count'] = 0
                flash('Too many wrong PIN attempts. Locked for 60 seconds.', 'error')
            else:
                flash(f'Invalid Admin PIN. ({5 - fails} attempts left)', 'error')

    return render_template('admin_login.html')


@app.route('/admin/logout', methods=['GET', 'POST'])
def admin_logout():
    session.pop('admin_authenticated', None)
    session.pop('admin_pin_id', None)
    session.pop('admin_pin_label', None)
    session.modified = True
    flash('Admin panel locked successfully.', 'success')
    return redirect(url_for('admin_login'))


# ================= ADMIN PANEL ROUTES =================
@app.route('/admin')
@admin_required
def admin():
    tab = request.args.get('tab', 'overview')
    brand_filter = request.args.get('brand', '').strip()
    search_q = request.args.get('q', '').strip()

    prod_query = Product.query
    if brand_filter:
        prod_query = prod_query.filter_by(brand=brand_filter)
    if search_q:
        prod_query = prod_query.filter(
            Product.name.ilike(f'%{search_q}%') | Product.brand.ilike(f'%{search_q}%')
        )
    products = prod_query.order_by(Product.id.desc()).all()
    all_products_count = Product.query.count()
    live_products_count = Product.query.filter_by(is_demo=False).count()
    demo_products_count = Product.query.filter_by(is_demo=True).count()

    orders = Order.query.order_by(Order.created_at.desc()).limit(50).all()
    brands = Brand.query.order_by(Brand.sort_order.asc(), Brand.name.asc()).all()
    reviews = Review.query.order_by(Review.id.desc()).all()
    pins = AdminPin.query.order_by(AdminPin.id.asc()).all()
    active_pin_count = sum(1 for p in pins if p.is_active)

    return render_template(
        'admin.html',
        active_tab=tab,
        products=products,
        all_products_count=all_products_count,
        live_products_count=live_products_count,
        demo_products_count=demo_products_count,
        orders=orders,
        brands=brands,
        reviews=reviews,
        pins=pins,
        active_pin_count=active_pin_count,
        max_active_pins=MAX_ACTIVE_PINS,
        brand_filter=brand_filter,
        search_q=search_q,
        current_pin_label=session.get('admin_pin_label', 'Admin'),
        current_pin_id=session.get('admin_pin_id'),
    )


@app.route('/admin/product/add', methods=['GET', 'POST'])
@admin_required
def admin_add_product():
    brands = Brand.query.order_by(Brand.sort_order.asc(), Brand.name.asc()).all()
    if request.method == 'POST':
        orig = float(request.form.get('original_price') or 0)
        sell = float(request.form.get('selling_price') or 0)
        discount_val = request.form.get('discount')
        discount = float(discount_val) if discount_val not in (None, '') else max(0.0, orig - sell)
        imgs = parse_images_from_form(request.form, request.files)

        product = Product(
            name=request.form.get('name', '').strip(),
            brand=request.form.get('brand', '').strip(),
            category=(request.form.get('category') or request.form.get('brand') or 'Smartphones').strip(),
            original_price=orig,
            selling_price=sell,
            discount=discount,
            ram=request.form.get('ram', '').strip(),
            storage=request.form.get('storage', '').strip(),
            colour=request.form.get('colour', '').strip(),
            specifications=request.form.get('specifications', '').strip(),
            description=request.form.get('description', '').strip(),
            stock=int(request.form.get('stock') or 0),
            condition=request.form.get('condition', 'New'),
            warranty=request.form.get('warranty', '').strip(),
            images=json.dumps(imgs),
            is_featured='is_featured' in request.form,
            is_best_seller='is_best_seller' in request.form,
            is_latest='is_latest' in request.form,
            is_demo='is_demo' in request.form,
        )
        db.session.add(product)
        db.session.commit()
        flash(f'"{product.name}" added successfully!', 'success')
        return redirect(url_for('admin', tab='products'))

    return render_template('admin_add_product.html', brands=brands)


@app.route('/admin/product/<int:product_id>/edit', methods=['GET', 'POST'])
@admin_required
def admin_edit_product(product_id):
    product = Product.query.get_or_404(product_id)
    brands = Brand.query.order_by(Brand.sort_order.asc(), Brand.name.asc()).all()

    if request.method == 'POST':
        orig = float(request.form.get('original_price') or 0)
        sell = float(request.form.get('selling_price') or 0)
        discount_val = request.form.get('discount')
        discount = float(discount_val) if discount_val not in (None, '') else max(0.0, orig - sell)
        imgs = parse_images_from_form(request.form, request.files)

        product.name = request.form.get('name', '').strip()
        product.brand = request.form.get('brand', '').strip()
        product.category = (request.form.get('category') or request.form.get('brand') or 'Smartphones').strip()
        product.original_price = orig
        product.selling_price = sell
        product.discount = discount
        product.ram = request.form.get('ram', '').strip()
        product.storage = request.form.get('storage', '').strip()
        product.colour = request.form.get('colour', '').strip()
        product.specifications = request.form.get('specifications', '').strip()
        product.description = request.form.get('description', '').strip()
        product.stock = int(request.form.get('stock') or 0)
        product.condition = request.form.get('condition', 'New')
        product.warranty = request.form.get('warranty', '').strip()
        product.images = json.dumps(imgs)
        product.is_featured = 'is_featured' in request.form
        product.is_best_seller = 'is_best_seller' in request.form
        product.is_latest = 'is_latest' in request.form
        product.is_demo = 'is_demo' in request.form

        db.session.commit()
        flash(f'"{product.name}" updated successfully!', 'success')
        return redirect(url_for('admin', tab='products'))

    return render_template('admin_edit_product.html', product=product, brands=brands)


@app.route('/admin/product/<int:product_id>/quick-update', methods=['POST'])
@admin_required
def admin_quick_update_product(product_id):
    product = Product.query.get_or_404(product_id)
    if 'selling_price' in request.form:
        product.selling_price = float(request.form.get('selling_price') or product.selling_price)
    if 'stock' in request.form:
        product.stock = int(request.form.get('stock') or 0)
    if 'toggle_field' in request.form:
        field = request.form.get('toggle_field')
        if field in ('is_featured', 'is_best_seller', 'is_latest', 'is_demo'):
            setattr(product, field, not getattr(product, field))
    db.session.commit()
    flash(f'Updated {product.name}.', 'success')
    return redirect(url_for('admin', tab='products', brand=request.args.get('brand', ''), q=request.args.get('q', '')))


@app.route('/admin/product/<int:product_id>/delete', methods=['POST'])
@admin_required
def admin_delete_product(product_id):
    product = Product.query.get_or_404(product_id)
    name = product.name
    db.session.delete(product)
    db.session.commit()
    flash(f'"{name}" deleted successfully.', 'success')
    return redirect(url_for('admin', tab='products'))


@app.route('/admin/order/<int:order_id>/update', methods=['POST'])
@admin_required
def admin_update_order(order_id):
    order = Order.query.get_or_404(order_id)
    order.status = request.form.get('status')
    db.session.commit()
    flash(f'Order {order.order_id} status updated to {order.status}.', 'success')
    return redirect(url_for('admin', tab='orders'))


@app.route('/admin/order/<int:order_id>/delete', methods=['POST'])
@admin_required
def admin_delete_order(order_id):
    order = Order.query.get_or_404(order_id)
    db.session.delete(order)
    db.session.commit()
    flash('Order deleted.', 'success')
    return redirect(url_for('admin', tab='orders'))


# Brand Management Routes
@app.route('/admin/brand/add', methods=['POST'])
@admin_required
def admin_add_brand():
    name = (request.form.get('name') or '').strip()
    display_name = (request.form.get('display_name') or name).strip()
    if not name:
        flash('Brand name is required.', 'error')
        return redirect(url_for('admin', tab='brands'))

    if Brand.query.filter_by(name=name).first():
        flash(f'Brand "{name}" already exists.', 'error')
        return redirect(url_for('admin', tab='brands'))

    slug = slugify(name)
    if Brand.query.filter_by(slug=slug).first():
        slug = f"{slug}-{uuid.uuid4().hex[:4]}"

    brand = Brand(
        name=name,
        slug=slug,
        display_name=display_name,
        tagline=(request.form.get('tagline') or '').strip(),
        emoji=(request.form.get('emoji') or '📱').strip(),
        accent_color=(request.form.get('accent_color') or '#6366f1').strip(),
        sort_order=int(request.form.get('sort_order') or 20),
        show_on_home='show_on_home' in request.form,
        is_active='is_active' in request.form,
    )
    db.session.add(brand)
    db.session.commit()
    flash(f'Brand "{name}" added!', 'success')
    return redirect(url_for('admin', tab='brands'))


@app.route('/admin/brand/<int:brand_id>/update', methods=['POST'])
@admin_required
def admin_update_brand(brand_id):
    brand = Brand.query.get_or_404(brand_id)
    old_name = brand.name
    new_name = (request.form.get('name') or brand.name).strip()

    if new_name != old_name:
        if Brand.query.filter(Brand.name == new_name, Brand.id != brand_id).first():
            flash('Another brand already uses that name.', 'error')
            return redirect(url_for('admin', tab='brands'))
        Product.query.filter_by(brand=old_name).update({'brand': new_name})
        brand.name = new_name

    brand.display_name = (request.form.get('display_name') or new_name).strip()
    brand.tagline = (request.form.get('tagline') or '').strip()
    brand.emoji = (request.form.get('emoji') or '📱').strip()
    brand.accent_color = (request.form.get('accent_color') or '#6366f1').strip()
    brand.sort_order = int(request.form.get('sort_order') or brand.sort_order)
    brand.show_on_home = 'show_on_home' in request.form
    brand.is_active = 'is_active' in request.form

    db.session.commit()
    flash(f'Brand "{brand.display_name}" updated!', 'success')
    return redirect(url_for('admin', tab='brands'))


@app.route('/admin/brand/<int:brand_id>/delete', methods=['POST'])
@admin_required
def admin_delete_brand(brand_id):
    brand = Brand.query.get_or_404(brand_id)
    db.session.delete(brand)
    db.session.commit()
    flash(f'Brand "{brand.name}" deleted.', 'success')
    return redirect(url_for('admin', tab='brands'))


# Website Content & UI CMS Route
@app.route('/admin/settings/save', methods=['POST'])
@admin_required
def admin_save_settings():
    toggle_keys = {
        'show_announcement',
        'show_developer_title',
        'show_featured_section',
        'show_latest_section',
        'show_bestseller_section',
        'show_iphone_section',
        'show_brand_sections',
        'show_why_section',
        'show_reviews_section',
        'show_contact_section',
    }
    for key in DEFAULT_SETTINGS:
        if key in toggle_keys:
            set_setting(key, 'true' if key in request.form else 'false')
        elif key in request.form:
            set_setting(key, request.form.get(key, '').strip())

    if 'logo_file' in request.files:
        f = request.files['logo_file']
        if f and f.filename:
            ext = f.filename.rsplit('.', 1)[-1].lower() if '.' in f.filename else ''
            if ext in ALLOWED_IMAGE_EXTENSIONS:
                safe_name = secure_filename(f.filename)
                unique_name = f"logo_{uuid.uuid4().hex[:8]}_{safe_name}"
                f.save(os.path.join(UPLOAD_FOLDER, unique_name))
                set_setting('logo_image', f"/static/uploads/{unique_name}")

    db.session.commit()
    flash('Website UI & content updated live!', 'success')
    return redirect(url_for('admin', tab='cms'))


# Customer Reviews Management Routes
@app.route('/admin/review/add', methods=['POST'])
@admin_required
def admin_add_review():
    name = (request.form.get('customer_name') or '').strip()
    comment = (request.form.get('comment') or '').strip()
    if not name or not comment:
        flash('Customer name and review text are required.', 'error')
        return redirect(url_for('admin', tab='reviews'))
    initials = (request.form.get('initials') or ''.join(w[0].upper() for w in name.split()[:2]))[:4]
    review = Review(
        customer_name=name,
        initials=initials or 'CU',
        rating=max(1, min(5, int(request.form.get('rating') or 5))),
        comment=comment,
        is_active=True,
    )
    db.session.add(review)
    db.session.commit()
    flash('Customer review added!', 'success')
    return redirect(url_for('admin', tab='reviews'))


@app.route('/admin/review/<int:review_id>/update', methods=['POST'])
@admin_required
def admin_update_review(review_id):
    review = Review.query.get_or_404(review_id)
    review.customer_name = (request.form.get('customer_name') or review.customer_name).strip()
    review.initials = (request.form.get('initials') or review.initials).strip()[:4]
    review.rating = max(1, min(5, int(request.form.get('rating') or review.rating)))
    review.comment = (request.form.get('comment') or review.comment).strip()
    review.is_active = 'is_active' in request.form
    db.session.commit()
    flash('Review updated!', 'success')
    return redirect(url_for('admin', tab='reviews'))


@app.route('/admin/review/<int:review_id>/delete', methods=['POST'])
@admin_required
def admin_delete_review(review_id):
    review = Review.query.get_or_404(review_id)
    db.session.delete(review)
    db.session.commit()
    flash('Review deleted.', 'success')
    return redirect(url_for('admin', tab='reviews'))


# ================= ADMIN PIN SECURITY ROUTES (ONLY ACCESSIBLE INSIDE ADMIN) =================
def _validate_pin_format(pin_value):
    return bool(pin_value) and 4 <= len(pin_value) <= 12 and ' ' not in pin_value


@app.route('/admin/pins/create', methods=['POST'])
@admin_required
def admin_create_pin():
    label = (request.form.get('label') or '').strip() or 'Admin PIN'
    new_pin = normalize_pin_input(request.form.get('new_pin'))
    confirm_pin = normalize_pin_input(request.form.get('confirm_pin'))

    if not _validate_pin_format(new_pin):
        flash('PIN must be 4 to 12 characters with no spaces.', 'error')
        return redirect(url_for('admin', tab='security'))

    if new_pin != confirm_pin:
        flash('New PIN and Confirm PIN do not match.', 'error')
        return redirect(url_for('admin', tab='security'))

    active_pins = AdminPin.query.filter_by(is_active=True).all()
    if len(active_pins) >= MAX_ACTIVE_PINS:
        flash(f'Maximum {MAX_ACTIVE_PINS} active PINs can run simultaneously. Disable or delete one first.', 'error')
        return redirect(url_for('admin', tab='security'))

    for existing in AdminPin.query.all():
        if check_password_hash(existing.pin_hash, new_pin):
            flash('This PIN is already in use on another slot. Choose a unique PIN.', 'error')
            return redirect(url_for('admin', tab='security'))

    pin_row = AdminPin(
        label=label,
        pin_hash=generate_password_hash(new_pin),
        is_active=True,
    )
    db.session.add(pin_row)
    db.session.commit()
    flash(f'New active PIN "{label}" created successfully!', 'success')
    return redirect(url_for('admin', tab='security'))


@app.route('/admin/pins/<int:pin_id>/change', methods=['POST'])
@admin_required
def admin_change_pin(pin_id):
    pin_row = AdminPin.query.get_or_404(pin_id)
    label = (request.form.get('label') or pin_row.label).strip()
    new_pin = normalize_pin_input(request.form.get('new_pin'))
    confirm_pin = normalize_pin_input(request.form.get('confirm_pin'))

    pin_row.label = label
    if new_pin:
        if not _validate_pin_format(new_pin):
            flash('PIN must be 4 to 12 characters with no spaces.', 'error')
            return redirect(url_for('admin', tab='security'))
        if new_pin != confirm_pin:
            flash('New PIN and Confirm PIN do not match.', 'error')
            return redirect(url_for('admin', tab='security'))
        for existing in AdminPin.query.filter(AdminPin.id != pin_id).all():
            if check_password_hash(existing.pin_hash, new_pin):
                flash('Another PIN slot already uses this PIN.', 'error')
                return redirect(url_for('admin', tab='security'))
        pin_row.pin_hash = generate_password_hash(new_pin)

    if session.get('admin_pin_id') == pin_row.id:
        session['admin_pin_label'] = pin_row.label

    db.session.commit()
    flash(f'PIN "{pin_row.label}" updated successfully!', 'success')
    return redirect(url_for('admin', tab='security'))


@app.route('/admin/pins/<int:pin_id>/toggle', methods=['POST'])
@admin_required
def admin_toggle_pin(pin_id):
    pin_row = AdminPin.query.get_or_404(pin_id)
    active_count = AdminPin.query.filter_by(is_active=True).count()

    if pin_row.is_active:
        if active_count <= 1:
            flash('Cannot disable the last active PIN!', 'error')
            return redirect(url_for('admin', tab='security'))
        pin_row.is_active = False
    else:
        if active_count >= MAX_ACTIVE_PINS:
            flash(f'Maximum {MAX_ACTIVE_PINS} active PINs allowed simultaneously.', 'error')
            return redirect(url_for('admin', tab='security'))
        pin_row.is_active = True

    db.session.commit()
    flash(f'PIN "{pin_row.label}" is now {"Active" if pin_row.is_active else "Disabled"}.', 'success')
    return redirect(url_for('admin', tab='security'))


@app.route('/admin/pins/<int:pin_id>/delete', methods=['POST'])
@admin_required
def admin_delete_pin(pin_id):
    pin_row = AdminPin.query.get_or_404(pin_id)
    active_count = AdminPin.query.filter_by(is_active=True).count()
    if pin_row.is_active and active_count <= 1:
        flash('Cannot delete the last active PIN!', 'error')
        return redirect(url_for('admin', tab='security'))

    label = pin_row.label
    db.session.delete(pin_row)
    db.session.commit()
    flash(f'PIN "{label}" deleted.', 'success')
    return redirect(url_for('admin', tab='security'))


# Initialize & Migrate Database
def init_db():
    with app.app_context():
        db.create_all()

        # Seed default site settings
        for k, v in DEFAULT_SETTINGS.items():
            if not SiteSetting.query.get(k):
                db.session.add(SiteSetting(key=k, value=v))

        # Seed initial Master Admin PIN only if none exist
        if AdminPin.query.count() == 0:
            db.session.add(AdminPin(
                label='Master Owner PIN',
                pin_hash=generate_password_hash(INITIAL_MASTER_PIN),
                is_active=True,
            ))

        # Seed all mobile brands
        for b in DEFAULT_BRANDS:
            if not Brand.query.filter_by(name=b['name']).first():
                db.session.add(Brand(
                    name=b['name'],
                    slug=b['slug'],
                    display_name=b['display_name'],
                    tagline=b['tagline'],
                    emoji=b['emoji'],
                    accent_color=b['accent_color'],
                    sort_order=b['sort_order'],
                    show_on_home=True,
                    is_active=True,
                ))

        # Seed customer reviews if none exist
        if Review.query.count() == 0:
            for r in DEFAULT_REVIEWS:
                db.session.add(Review(**r))

        # Seed full catalog once (preserving later admin edits/deletions)
        seeded_flag = SiteSetting.query.get('catalog_seeded_v2')
        if not seeded_flag:
            # Make any previously seeded demo products live & clear broken external demo URLs if needed
            for existing in Product.query.all():
                existing.is_demo = False
            for p_data in DEFAULT_PRODUCTS:
                exists = Product.query.filter_by(name=p_data['name'], brand=p_data['brand']).first()
                if not exists:
                    db.session.add(Product(**p_data))
            db.session.add(SiteSetting(key='catalog_seeded_v2', value='true'))

        db.session.commit()


if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
