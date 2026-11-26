"""Alembic migration: create usage_events table"""
import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision = '0003_create_usage_events'
down_revision = '0002_add_subscriptions'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'usage_events',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('user_id', sa.String(length=128), nullable=False, index=True),
        sa.Column('event_type', sa.String(length=64), nullable=False),
        sa.Column('model', sa.String(length=64), nullable=True),
        sa.Column('tokens', sa.Integer(), nullable=True),
        sa.Column('estimated_cost_cents', sa.Integer(), nullable=True),
        sa.Column('metadata', sa.JSON(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now()),
    )


def downgrade():
    op.drop_table('usage_events')
