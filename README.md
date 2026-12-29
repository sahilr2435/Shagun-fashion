# Shagun Fashion — online denim shop

A Django store for women's jeans with a responsive storefront, product search and filters, size and wash selection, customer accounts, a persistent shopping bag for both guests and signed-in customers, wishlists, cash-on-delivery checkout, stock tracking, order history, and a Django admin catalog.

## Run locally

From this folder, use the Python environment set up for this project:

```powershell
python manage.py migrate
python manage.py seed_catalog
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. The store's staff dashboard is at `/admin/`; make a staff account with `python manage.py createsuperuser`.

## Manage products and orders

Use the staff dashboard to add categories and products, set live prices and inventory, add photos, choose available waist sizes and washes (comma-separated), and feature new pairs. Orders and their item details appear in **Orders**; change status there as the order is packed and shipped. `seed_catalog` adds six editable starter listings and is safe to run more than once.

## Payments and deployment

Checkout currently accepts cash on delivery. Card and UPI payments need a payment provider account and its private keys; none were supplied, so the shop does not collect online payment details.

For hosting, set `DJANGO_SECRET_KEY` to a fresh private value, set `DJANGO_DEBUG=false`, and set `DJANGO_ALLOWED_HOSTS` to the site's hostnames. HTTPS redirects are enabled in production mode by default; set `DJANGO_SSL_REDIRECT=false` only if HTTPS is terminated elsewhere and that is configured deliberately. Serve the collected Django static files and uploaded `media/` product photos with the hosting platform or object storage.
