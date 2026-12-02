import asyncio

from sqlalchemy import text

from app.database.session import engine


async def main():
    async with engine.connect() as connection:
        result = await connection.execute(
            text(
                """
                SELECT
                    id,
                    name,
                    city,
                    locality,
                    category,
                    average_rating,
                    review_count
                FROM vendors
                ORDER BY id;
                """
            )
        )

        rows = result.mappings().all()

        print("\nVENDORS:")
        print("-" * 80)

        for row in rows:
            print(dict(row))

        print("-" * 80)
        print(f"TOTAL VENDORS: {len(rows)}")


if __name__ == "__main__":
    asyncio.run(main())