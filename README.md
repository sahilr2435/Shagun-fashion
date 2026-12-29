# SHAGUN FASHION

Responsive Django storefront for women's jeans. The runnable Django project is in `config/` and `fashionstore/store/`; `manage.py`, SQLite development database, and `requirements.txt` are at the workspace root.

## Run locally (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_catalog
python manage.py createsuperuser
python manage.py runserver
```

Visit http://127.0.0.1:8000/ for the shop and http://127.0.0.1:8000/admin/ for catalog and order management. Product photos can be added in the product admin. Use `python manage.py seed_catalog` to load the starter assortment. Password reset emails print in the development server console.

## Main files

- `config/settings.py`: apps, security, SQLite/MySQL configuration, static and media paths.
- `config/urls.py`: admin, storefront, and development media routes.
- `fashionstore/store/models.py`: categories, products, cart, wishlist and orders.
- `fashionstore/store/views.py`, `urls.py`, `forms.py`, `admin.py`: storefront operations, routes, and staff tools.
- `fashionstore/store/templates/store/`: pages and reusable product-card template.
- `fashionstore/store/static/css/style.css`, `static/js/script.js`: responsive storefront styling and interactions.
- `fashionstore/store/management/commands/seed_catalog.py`: sample catalog loader.

## Available features

Product catalog search, fit/category/size/wash filters, sorting and pagination; guest and signed-in carts; account registration/login/logout, profile and password reset/change; member wishlist and order history; cash-on-delivery checkout with server-side stock checks and transaction-protected order creation; contact form; Django admin catalog, image, inventory, and order-status management.

## MySQL deployment

Install a MySQL server and the `mysqlclient` driver, then set `DB_ENGINE=mysql`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and optionally `DB_PORT`. For production also set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=false`, and comma-separated `DJANGO_ALLOWED_HOSTS`; serve static/media through a production web server and use persistent media storage. SQLite remains the default.

## Payments

Cash on delivery is implemented. Online payment is not enabled: Razorpay requires merchant credentials, a payment intent/callback flow, and signature verification. Do not collect or mark online payments as paid until that integration is configured and verified.
