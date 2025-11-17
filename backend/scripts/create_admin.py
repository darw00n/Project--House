#!/usr/bin/env python3
"""
Script to create an initial admin user.
"""
import asyncio
import sys
from sqlalchemy import select

# Add parent directory to path
sys.path.insert(0, '/app')

from app.core.database import async_session
from app.models.user import User, UserRole
from app.core.security import get_password_hash


async def create_admin():
    """Create initial admin user if not exists."""
    async with async_session() as session:
        # Check if admin exists
        result = await session.execute(
            select(User).where(User.email == "admin@example.com")
        )
        existing_user = result.scalar_one_or_none()

        if existing_user:
            print("✅ Admin user already exists")
            return

        # Create admin user
        admin = User(
            email="admin@example.com",
            hashed_password=get_password_hash("admin123"),
            full_name="Admin User",
            role=UserRole.ADMIN,
            is_active=True,
            is_superuser=True
        )

        session.add(admin)
        await session.commit()

        print("✅ Admin user created successfully!")
        print("   Email: admin@example.com")
        print("   Password: admin123")
        print("   ⚠️  Please change this password immediately!")


if __name__ == "__main__":
    asyncio.run(create_admin())
