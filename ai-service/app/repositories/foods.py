from typing import List

from pydantic import BaseModel, ConfigDict
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.base import ReadOnlyRepository


class FoodRecord(BaseModel):
    model_config = ConfigDict(extra="ignore")

    food_id: int
    vendor_id: int
    vendor_name: str
    food_name: str
    description: str | None = None
    price: float
    category: str | None = None
    city: str | None = None
    address: str | None = None
    is_available: bool = True
    is_veg: bool = True


class FoodRepository(ReadOnlyRepository):

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)

    async def list_active(
        self,
        limit: int = 5000,
    ) -> List[FoodRecord]:

        result = await self.session.execute(
            text(
                """
                SELECT
                    f.id AS food_id,
                    f.vendor_id,
                    v.name AS vendor_name,
                    f.name AS food_name,
                    f.description,
                    f.price,
                    c.name AS category,
                    v.city,
                    v.address,
                    f.is_available,
                    f.is_veg
                FROM foods f
                INNER JOIN vendors v
                    ON v.id = f.vendor_id
                LEFT JOIN categories c
                    ON c.id = f.category_id
                WHERE f.deleted_at IS NULL
                  AND v.deleted_at IS NULL
                  AND v.is_active = TRUE
                ORDER BY f.id
                LIMIT :limit
                """
            ),
            {"limit": limit},
        )

        return [
            FoodRecord.model_validate(row._mapping)
            for row in result
        ]