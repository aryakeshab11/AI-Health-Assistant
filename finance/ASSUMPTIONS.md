assumptions
"""Conservative unit economics for AI Health Coach.

To update: edit the values below and regenerate the CSV.
"""

# Expected monthly active users (MAU) scenarios
maus = [1000, 10000, 50000, 100000]

# Pricing assumptions
base_price_usd = 3.99
base_billing_interval_months = 6
annual_price_per_user_usd = base_price_usd * 2

# Payment processing assumptions (approximate Stripe card fees in the US)
stripe_fee_rate = 0.029
stripe_fixed_fee = 0.30

# Support reserve policy: 25% of net revenue reserved for support operations
support_reserve_rate = 0.25

# Usage assumptions per active user per month (conservative defaults)
queries_per_user_per_month = 30
estimated_llm_cost_per_query_usd = 0.03
infra_cost_per_user_per_month_usd = 2.50
support_cost_per_user_per_month_usd = 0.75
ops_cost_per_user_per_month_usd = 1.25

# Tax assumptions (placeholder)
tax_rate = 0.0

def gross_revenue_per_user_year_usd():
    return base_price_usd * 2

def stripe_fee_per_transaction_usd():
    return stripe_fee_rate * base_price_usd + stripe_fixed_fee

def net_revenue_per_user_year_usd():
    return gross_revenue_per_user_year_usd() - stripe_fee_per_transaction_usd() * 2

def support_reserve_per_user_year_usd():
    return net_revenue_per_user_year_usd() * support_reserve_rate

def remaining_after_support_per_user_year_usd():
    return net_revenue_per_user_year_usd() - support_reserve_per_user_year_usd()

def llm_cost_per_user_year_usd():
    return queries_per_user_per_month * estimated_llm_cost_per_query_usd * 12

def base_operating_cost_per_user_year_usd():
    return (infra_cost_per_user_per_month_usd + support_cost_per_user_per_month_usd + ops_cost_per_user_per_month_usd) * 12

def net_margin_per_user_year_usd():
    return remaining_after_support_per_user_year_usd() - llm_cost_per_user_year_usd() - base_operating_cost_per_user_year_usd()

# Scenario table
# columns: mau, gross_annual_revenue_usd, net_after_fees_usd, support_reserve_usd, remaining_after_support_usd, llm_cost_usd, ops_cost_usd, net_margin_usd
