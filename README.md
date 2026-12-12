# iPHONE HOUSE - Premium Mobile E-Commerce Website

A complete, production-ready e-commerce website for iPHONE HOUSE mobile shop.

## Features

- **Premium Apple-inspired Design**: Dark theme with glass effects, smooth animations
- **Product Catalog**: Complete catalog with filtering, search, and sorting
- **Shopping Cart**: Fully functional cart with session persistence
- **Checkout System**: Complete checkout with customer details collection
- **WhatsApp Notifications**: Automatic order notifications to shop owners
- **Admin Panel**: Manage products and view orders
- **Responsive Design**: Works on all devices (mobile, tablet, desktop)
- **Demo Products**: Sample products marked as demo until real inventory is added

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python app.py
```

The website will be available at `http://localhost:5000`

## Configuration

### WhatsApp Business Cloud API Setup

To enable automatic WhatsApp order notifications, you need to configure the WhatsApp Business Cloud API:

1. **Create a Meta Developer Account**
   - Go to [developers.facebook.com](https://developers.facebook.com)
   - Create a new app
   - Select "Business" type

2. **Add WhatsApp Product**
   - In your app dashboard, add "WhatsApp" product
   - Follow the setup instructions

3. **Get Your Credentials**
   - Phone Number ID
   - Access Token (with message sending permissions)

4. **Update .env File**
   ```
   WHATSAPP_API_URL=https://graph.facebook.com/v18.0
   WHATSAPP_PHONE_ID=your-phone-id
   WHATSAPP_ACCESS_TOKEN=your-access-token
   ```

The configured WhatsApp contacts are:
- Sahil Angii: +91 78912 05490
- Avi Angi: +91 76657 90002

### Admin Panel

Access the admin panel at `/admin` to:
- Add new products
- Edit existing products
- Delete products
- View and manage orders
- Update order status

### Adding Products

1. Go to `/admin/product/add`
2. Fill in product details:
   - Name, Brand, Category
   - Original Price, Selling Price, Discount
   - RAM, Storage, Colour
   - Specifications, Description
   - Stock, Condition, Warranty
   - Image URLs (one per line)
3. Set product flags (Featured, Best Seller, Latest)
4. Mark as "Demo Product" if it's a sample (checked by default)
5. Click "Add Product"

### Managing Demo Products

Demo products are marked with a yellow badge and warning message. To make a product live:
1. Go to `/admin`
2. Click "Edit" on the product
3. Uncheck "Demo Product" checkbox
4. Click "Update Product"

## Project Structure

```
iphone house suratgarh/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables
├── .env.example          # Environment variables template
├── templates/            # HTML templates
│   ├── base.html         # Base template with navigation
│   ├── index.html        # Homepage
│   ├── shop.html        # Product catalog
│   ├── product.html     # Product detail page
│   ├── cart.html        # Shopping cart
│   ├── checkout.html    # Checkout page
│   ├── order_confirmation.html  # Order confirmation
│   ├── admin.html       # Admin panel
│   ├── admin_add_product.html   # Add product form
│   └── admin_edit_product.html  # Edit product form
├── static/               # Static files
│   ├── css/             # Custom CSS (if needed)
│   ├── js/              # Custom JavaScript (if needed)
│   └── images/          # Local images
└── iphone_house.db      # SQLite database (created automatically)
```

## Payment Methods

The website supports:
- **Cash on Delivery**: Pay when you receive the product
- **UPI Payment**: Pay via UPI (Google Pay, PhonePe, etc.)
- **Pay at Shop**: Visit the shop to pay and collect

**Note**: Online payment verification requires integration with a payment gateway (Razorpay, Stripe, etc.). Currently, the system records the payment method choice but does not process actual payments.

## Brand Identity

- **Shop Name**: iPHONE HOUSE
- **Tagline**: BUY | MOBILE | SELL
- **Theme**: Premium black and white with indigo accents

## Database

The application uses SQLite database with the following tables:
- `product`: Products with all details
- `order`: Customer orders
- `customer`: Customer information

## Security Notes

- Change the `SECRET_KEY` in `.env` for production
- Use environment variables for sensitive data
- Enable HTTPS in production
- Implement proper authentication for admin panel (currently open for demo)

## Customization

### Adding Your Logo

1. Place your logo image in `static/images/`
2. Update the logo in `templates/base.html`:
   ```html
   <img src="/static/images/your-logo.png" alt="iPHONE HOUSE">
   ```

### Changing Colors

Edit the CSS variables in `templates/base.html`:
```css
:root {
    --bg-primary: #0a0a0a;
    --bg-secondary: #1a1a1a;
    --accent: #6366f1;
    /* ... */
}
```

## Troubleshooting

### Database Issues
If you encounter database errors, delete `iphone_house.db` and restart the app. It will recreate the database with demo products.

### WhatsApp Not Working
- Verify your WHATSAPP_ACCESS_TOKEN and WHATSAPP_PHONE_ID
- Check that your Meta app has the correct permissions
- Ensure the phone numbers are in the correct format (without + or spaces)

### Port Already in Use
If port 5000 is in use, change the port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

## Production Deployment

For production deployment:

1. **Use a production WSGI server** (Gunicorn, uWSGI)
2. **Enable HTTPS** with SSL certificates
3. **Use a production database** (PostgreSQL, MySQL)
4. **Add authentication** for admin panel
5. **Configure proper logging**
6. **Set up monitoring and backups**

Example with Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Support

For support, contact:
- Sahil Angii: +91 78912 05490
- Avi Angi: +91 76657 90002

## License

This project is proprietary to iPHONE HOUSE.
