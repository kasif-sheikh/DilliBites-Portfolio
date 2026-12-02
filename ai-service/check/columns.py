import asyncio

from sqlalchemy import text
from app.database.session import engine


async def main():
    async with engine.connect() as connection:
        result = await connection.execute(
            text(
                """
                SELECT column_name, data_type
                FROM information_schema.columns
                WHERE table_name = 'vendors'
                ORDER BY ordinal_position;
                """
            )
        )

        for row in result.mappings():
            print(row["column_name"], "->", row["data_type"])

    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())