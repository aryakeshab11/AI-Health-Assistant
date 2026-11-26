"""create licenses table

Revision ID: 0001_create_licenses
Revises: 
Create Date: 2026-10-19 01:30:00.000000
"""
import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision = '0001_create_licenses'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'licenses',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('license_key', sa.String(length=64), nullable=False, unique=True),
        sa.Column('user_id', sa.String(length=128), nullable=True),
        sa.Column('provider', sa.String(length=64), nullable=True),
        sa.Column('amount_usd', sa.Float(), nullable=True),
        sa.Column('currency', sa.String(length=10), nullable=True),
        sa.Column('amount_local', sa.Float(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.Column('trial_expires_at', sa.DateTime(), nullable=True),
        sa.Column('active', sa.Boolean(), nullable=True),
        sa.Column('session_id', sa.String(length=128), nullable=True),
    )


def downgrade():
    op.drop_table('licenses')
