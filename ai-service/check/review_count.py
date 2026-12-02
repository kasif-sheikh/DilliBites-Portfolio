import asyncio
from sqlalchemy import text
from app.database.session import engine

async def main():
    async with engine.connect() as connection:

        result = await connection.execute(
            text("""
                SELECT
                    COUNT(*) AS total,
                    COUNT(*) FILTER (WHERE deleted_at IS NULL) AS active,
                    COUNT(*) FILTER (WHERE deleted_at IS NOT NULL) AS deleted
                FROM reviews
            """)
        )

        print("REVIEW COUNTS:")
        print(dict(result.mappings().first()))

        print("\nALL REVIEWS:")

        result = await connection.execute(
            text("""
                SELECT
                    id,
                    vendor_id,
                    user_id,
                    rating,
                    text,
                    created_at,
                    deleted_at
                FROM reviews
                ORDER BY id
            """)
        )

        for row in result.mappings():
            print(dict(row))

    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
