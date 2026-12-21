#!/usr/bin/env bash
# Create Stripe product + recurring price for $3.99 every 6 months (interval_count=6 months)
# Requires: STRIPE_API_KEY env var set to a secret key (test or live)
# Usage: STRIPE_API_KEY=sk_test_xxx ./scripts/create_stripe_price.sh

set -euo pipefail

if [[ -z "${STRIPE_API_KEY:-}" ]]; then
  echo "Please set STRIPE_API_KEY environment variable (use test key for testing)."
  exit 2
fi

# Create product
echo "Creating Stripe product 'AI Health Assistant Base (6-month)'..."
PRODUCT=$(curl -s -X POST https://api.stripe.com/v1/products \
  -u "$STRIPE_API_KEY": \
  -d "name=AI Health Assistant Base (6-month)" \
  -d "description=Base tier: $3.99 every 6 months (no ads)." )

PRODUCT_ID=$(echo "$PRODUCT" | jq -r '.id')
if [[ "$PRODUCT_ID" == "null" || -z "$PRODUCT_ID" ]]; then
  echo "Failed to create product: $PRODUCT"
  exit 3
fi

echo "Created product: $PRODUCT_ID"

# Create recurring price (amount in cents)
echo "Creating recurring price $3.99 every 6 months..."
PRICE=$(curl -s -X POST https://api.stripe.com/v1/prices \
  -u "$STRIPE_API_KEY": \
  -d "unit_amount=399" \
  -d "currency=usd" \
  -d "recurring[interval]=month" \
  -d "recurring[interval_count]=6" \
  -d "product=$PRODUCT_ID" )

PRICE_ID=$(echo "$PRICE" | jq -r '.id')
if [[ "$PRICE_ID" == "null" || -z "$PRICE_ID" ]]; then
  echo "Failed to create price: $PRICE"
  exit 4
fi

echo "Created price: $PRICE_ID"

echo "Product ID: $PRODUCT_ID"
echo "Price ID: $PRICE_ID"

echo "Store PRICE_ID in your deployment (STRIPE_PRICE_ID) and use it in Checkout creation." 
