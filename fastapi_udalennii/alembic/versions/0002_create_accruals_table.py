"""create accruals table

Revision ID: 0002_create_accruals
Revises: 0001_create_users
Create Date: 2025-12-09 00:00:00.000000
"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '0002_create_accruals'
down_revision = '0001_create_users'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'accruals',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('id_accrual', sa.String(), nullable=False, unique=True),
        sa.Column('accrual_date', sa.Date(), nullable=False),
        sa.Column('service_group', sa.String(), nullable=False),
        sa.Column('accrual_type', sa.String(), nullable=False),
        sa.Column('article', sa.String(), nullable=True),
        sa.Column('sku', sa.String(), nullable=True),
        sa.Column('product_name', sa.String(), nullable=True),
        sa.Column('quantity', sa.Integer(), nullable=True),
        sa.Column('seller_price', sa.Float(), nullable=True),
        sa.Column('order_received_date', sa.Date(), nullable=True),
        sa.Column('sales_platform', sa.String(), nullable=False),
        sa.Column('work_scheme', sa.String(), nullable=True),
        sa.Column('ozon_fee_pct', sa.Float(), nullable=True),
        sa.Column('localization_index_pct', sa.Float(), nullable=True),
        sa.Column('avg_delivery_hours', sa.Float(), nullable=True),
        sa.Column('total_amount_rub', sa.Numeric(precision=15, scale=2), nullable=False),
    )


def downgrade():
    op.drop_table('accruals')
