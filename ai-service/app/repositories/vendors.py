from typing import List, Optional

from pydantic import BaseModel, ConfigDict
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.base import ReadOnlyRepository


class FoodRecord(BaseModel):
    model_config = ConfigDict(extra="ignore")

    food_id: int
    vendor_id: int
    name: str
    description: Optional[str] = None
    price: float
    is_available: bool = True
    is_veg: bool = True


class VendorRecord(BaseModel):
    model_config = ConfigDict(extra="ignore")

    vendor_id: int
    name: str
    city: Optional[str] = None
    locality: Optional[str] = None
    category: Optional[str] = None
    average_rating: Optional[float] = None
    review_count: Optional[int] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None


class VendorRepository(ReadOnlyRepository):

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)

    async def get_by_id(
        self,
        vendor_id: int,
    ) -> Optional[VendorRecord]:

        result = await self.session.execute(
            text(
                """
                SELECT
                    id AS vendor_id,
                    name,
                    city,
                    avg_rating AS average_rating,
                    review_count,
                    latitude,
                    longitude
                FROM vendors
                WHERE id = :vendor_id
                  AND deleted_at IS NULL
                """
            ),
            {"vendor_id": vendor_id},
        )

        row = result.mappings().first()

        if not row:
            return None

        return VendorRecord.model_validate(dict(row))

    async def list_active(
        self,
        limit: int = 100,
    ) -> List[VendorRecord]:

        result = await self.session.execute(
            text(
                """
                SELECT
                    id AS vendor_id,
                    name,
                    city,
                    avg_rating AS average_rating,
                    review_count,
                    latitude,
                    longitude
                FROM vendors
                WHERE is_active = TRUE
                  AND deleted_at IS NULL
                ORDER BY
                    review_count DESC NULLS LAST,
                    avg_rating DESC NULLS LAST
                LIMIT :limit
                """
            ),
            {"limit": limit},
        )

        return [
            VendorRecord.model_validate(dict(row))
            for row in result.mappings()
        ]

    async def get_foods(
        self,
        vendor_id: int,
    ) -> List[FoodRecord]:

        result = await self.session.execute(
            text(
                """
                SELECT
                    id AS food_id,
                    vendor_id,
                    name,
                    description,
                    price,
                    is_available,
                    is_veg
                FROM foods
                WHERE vendor_id = :vendor_id
                  AND deleted_at IS NULL
                ORDER BY name ASC
                """
            ),
            {"vendor_id": vendor_id},
        )

        return [
            FoodRecord.model_validate(dict(row))
            for row in result.mappings()
        ]