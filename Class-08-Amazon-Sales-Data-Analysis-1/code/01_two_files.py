# A new case: Amazon sales data. The data is two files: orders and
# products. A first look at both, then info() on the product file.
# In Colab, run these four lines first (lines that start with ! are
# commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/101/214/original/amazon_data4.zip"
#   !wget -q $url
#   !unzip -o -q amazon_data4.zip
import pandas as pd

# The analytics team: orders in one file, the catalogue in another
orders = pd.read_csv('orders.csv')
products = pd.read_csv('products.csv')
print(orders.shape, products.shape)     # rows and columns of each

# orders: what was ordered and when. No price, no category
print(orders[['product_id', 'order_timestamp']].head(3))

# products: what each product is. Both files have product_id
print(products[['product_id', 'category',
                'actual_price', 'rating']].head(3))

# Is the catalogue clean? The type of each column, and how many
# cells are filled. The two prices are object: text
products.info()
