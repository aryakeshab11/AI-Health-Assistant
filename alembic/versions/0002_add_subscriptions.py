"""Alembic migration: add subscriptions table"""
import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision = '0002_add_subscriptions'
down_revision = '0001_create_licenses'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'subscriptions',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('license_id', sa.Integer(), sa.ForeignKey('licenses.id'), nullable=True),
        sa.Column('user_id', sa.String(length=128), nullable=True, index=True),
        sa.Column('stripe_customer_id', sa.String(length=128), nullable=True, unique=False),
        sa.Column('stripe_subscription_id', sa.String(length=128), nullable=True, unique=True),
        sa.Column('stripe_price_id', sa.String(length=128), nullable=True),
        sa.Column('billing_interval_months', sa.Integer(), nullable=True),
        sa.Column('next_billing_at', sa.DateTime(), nullable=True),
        sa.Column('status', sa.String(length=50), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now()),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.func.now(), onupdate=sa.func.now()),
    )


def downgrade():
    op.drop_table('subscriptions')
