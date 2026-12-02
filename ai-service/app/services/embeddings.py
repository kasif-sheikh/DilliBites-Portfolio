
from dataclasses import dataclass
from functools import lru_cache
from typing import Dict, List, Optional

from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.foods import FoodRepository
from app.repositories.reviews import ReviewRepository
from app.repositories.vendors import VendorRepository, VendorRecord
from app.vectorstore import (
    ChromaCollectionManager,
    VectorRecord,
    get_collection_manager,
)


@dataclass
class RebuildResult:
    collection_name: str
    processed_reviews: int
    embedded_reviews: int
    skipped_reviews: int
    processed_foods: int = 0
    embedded_foods: int = 0
    skipped_foods: int = 0
    embedding_id: Optional[str] = None


class EmbeddingService:

    def __init__(
        self,
        collection_manager: ChromaCollectionManager,
    ) -> None:

        self._collection_manager = collection_manager
        self._embedding_function = DefaultEmbeddingFunction()

    # =========================================================
    # GENERATE SINGLE EMBEDDING
    # =========================================================

    def generate_embedding(
        self,
        text: str,
    ) -> List[float]:

        normalized = text.strip()

        if not normalized:
            raise ValueError("text must not be empty")

        embedding = self._embedding_function(
            [normalized]
        )[0]

        return [
            float(value)
            for value in embedding
        ]

    # =========================================================
    # REBUILD FOOD + REVIEW EMBEDDINGS
    # =========================================================

    async def rebuild_embeddings(
        self,
        *,
        session: AsyncSession,
        collection_name: str,
        limit: int,
    ) -> RebuildResult:

        review_repository = ReviewRepository(session)
        vendor_repository = VendorRepository(session)
        food_repository = FoodRepository(session)

        # -----------------------------------------------------
        # 1. GET REVIEWS
        # -----------------------------------------------------

        reviews = await review_repository.list_recent(
            limit=limit
        )

        # -----------------------------------------------------
        # 2. GET VENDORS USED BY REVIEWS
        # -----------------------------------------------------

        vendor_ids = {
            review.vendor_id
            for review in reviews
        }

        vendor_map: Dict[int, VendorRecord] = {}

        for vendor_id in vendor_ids:

            vendor = await vendor_repository.get_by_id(
                vendor_id
            )

            if vendor:
                vendor_map[vendor_id] = vendor

        # -----------------------------------------------------
        # 3. GET FOODS
        # -----------------------------------------------------

        foods = await food_repository.list_active(
            limit=5000
        )

        records: List[VectorRecord] = []

        skipped_reviews = 0
        skipped_foods = 0

        embedded_reviews = 0
        embedded_foods = 0

        # -----------------------------------------------------
        # 4. CREATE FOOD EMBEDDINGS
        # -----------------------------------------------------

        for food in foods:

            food_name = (
                food.food_name or ""
            ).strip()

            if not food_name:
                skipped_foods += 1
                continue

            food_text = self._build_food_document(
                food
            )

            embedding = self.generate_embedding(
                food_text
            )

            metadata: Dict[str, object] = {
                "document_type": "food",
                "food_id": food.food_id,
                "vendor_id": food.vendor_id,
                "vendor_name": food.vendor_name,
                "food_name": food.food_name,
                "price": float(food.price),
                "is_available": bool(
                    food.is_available
                ),
                "is_veg": bool(
                    food.is_veg
                ),
            }

            if food.category:
                metadata["category"] = food.category

            if food.city:
                metadata["city"] = food.city

            if food.address:
                metadata["address"] = food.address

            records.append(
                VectorRecord(
                    record_id=f"food:{food.food_id}",
                    embedding=embedding,
                    document=food_text,
                    metadata=metadata,
                )
            )

            embedded_foods += 1

        # -----------------------------------------------------
        # 5. CREATE REVIEW EMBEDDINGS
        # -----------------------------------------------------

        for review in reviews:

            review_text = (
                review.review_text or ""
            ).strip()

            if not review_text:
                skipped_reviews += 1
                continue

            vendor = vendor_map.get(
                review.vendor_id
            )

            review_document = (
                self._build_review_document(
                    review=review,
                    vendor=vendor,
                )
            )

            embedding = self.generate_embedding(
                review_document
            )

            metadata = self._build_metadata(
                review=review,
                vendor=vendor,
            )

            metadata["document_type"] = "review"

            records.append(
                VectorRecord(
                    record_id=f"review:{review.review_id}",
                    embedding=embedding,
                    document=review_document,
                    metadata=metadata,
                )
            )

            embedded_reviews += 1

        # -----------------------------------------------------
        # 6. RESET OLD CHROMADB COLLECTION
        # -----------------------------------------------------

        self._collection_manager.reset_collection(
            collection_name
        )

        # -----------------------------------------------------
        # 7. INSERT FRESH EMBEDDINGS
        # -----------------------------------------------------

        if records:

            self._collection_manager.upsert(
                records,
                collection_name=collection_name,
            )

        # -----------------------------------------------------
        # 8. RETURN RESULT
        # -----------------------------------------------------

        return RebuildResult(
            collection_name=collection_name,
            processed_reviews=len(reviews),
            embedded_reviews=embedded_reviews,
            skipped_reviews=skipped_reviews,
            processed_foods=len(foods),
            embedded_foods=embedded_foods,
            skipped_foods=skipped_foods,
        )

    # =========================================================
    # CREATE SINGLE REVIEW EMBEDDING
    # =========================================================

    async def create_single_review(
        self,
        *,
        session: AsyncSession,
        review_id: int,
        vendor_id: int,
        text: str,
        rating: Optional[float] = None,
        review_date: Optional[str] = None,
        user_id: Optional[int] = None,
        collection_name: str,
    ) -> RebuildResult:

        review_repository = ReviewRepository(session)

        # 1. Fetch the existing database review
        review = await review_repository.get_by_id(
            review_id
        )

        if review is None:
            return RebuildResult(
                collection_name=collection_name,
                processed_reviews=0,
                embedded_reviews=0,
                skipped_reviews=1,
            )

        # 2. Verify vendor and optional user ID
        if review.vendor_id != vendor_id:
            return RebuildResult(
                collection_name=collection_name,
                processed_reviews=0,
                embedded_reviews=0,
                skipped_reviews=1,
            )

        if user_id is not None and review.user_id != user_id:
            return RebuildResult(
                collection_name=collection_name,
                processed_reviews=0,
                embedded_reviews=0,
                skipped_reviews=1,
            )

        # 3. Use the actual database review text
        review_text = (
            review.review_text or ""
        ).strip()

        if not review_text:
            return RebuildResult(
                collection_name=collection_name,
                processed_reviews=1,
                embedded_reviews=0,
                skipped_reviews=1,
            )

        # 4. Fetch vendor information
        vendor_repository = VendorRepository(session)

        vendor = await vendor_repository.get_by_id(
            review.vendor_id
        )

        # 5. Build enriched review document
        review_document = self._build_review_document(
            review=review,
            vendor=vendor,
        )

        # 6. Generate embedding
        embedding = self.generate_embedding(
            review_document
        )

        # 7. Prepare metadata
        metadata = self._build_metadata(
            review=review,
            vendor=vendor,
        )

        metadata["document_type"] = "review"

        # 8. Upsert only this review
        embedding_id = f"review:{review.review_id}"

        self._collection_manager.upsert(
            [
                VectorRecord(
                    record_id=embedding_id,
                    embedding=embedding,
                    document=review_document,
                    metadata=metadata,
                )
            ],
            collection_name=collection_name,
        )

        # 9. Return result
        return RebuildResult(
            collection_name=collection_name,
            processed_reviews=1,
            embedded_reviews=1,
            skipped_reviews=0,
            embedding_id=embedding_id,
        )

    # =========================================================
    # BUILD FOOD DOCUMENT
    # =========================================================

    @staticmethod
    def _build_food_document(food) -> str:

        lines = [
            f"Food: {food.food_name}",
            f"Vendor: {food.vendor_name}",
            f"Price: Rs. {food.price:g}",
            (
                "Vegetarian: "
                f"{'Yes' if food.is_veg else 'No'}"
            ),
            (
                "Available: "
                f"{'Yes' if food.is_available else 'No'}"
            ),
        ]

        if food.category:
            lines.append(
                f"Category: {food.category}"
            )

        if food.description:
            lines.append(
                f"Description: {food.description}"
            )

        if food.address:
            lines.append(
                f"Address: {food.address}"
            )

        if food.city:
            lines.append(
                f"City: {food.city}"
            )

        return "\n".join(lines)

    # =========================================================
    # BUILD REVIEW DOCUMENT
    # =========================================================

    @staticmethod
    def _build_review_document(
        review,
        vendor,
    ) -> str:

        if vendor is not None:
            vendor_name = vendor.name
        else:
            vendor_name = (
                f"Vendor ID {review.vendor_id}"
            )

        lines = [
            f"Vendor: {vendor_name}",
        ]

        if vendor is not None:

            if vendor.city:
                lines.append(
                    f"City: {vendor.city}"
                )

            if vendor.average_rating is not None:
                lines.append(
                    "Vendor average rating: "
                    f"{vendor.average_rating}"
                )

            if vendor.category:
                lines.append(
                    f"Category: {vendor.category}"
                )

        if review.rating is not None:
            lines.append(
                f"Review rating: {review.rating}"
            )

        lines.append(
            "Review: "
            f"{(review.review_text or '').strip()}"
        )

        return "\n".join(lines)

    # =========================================================
    # BUILD REVIEW METADATA
    # =========================================================

    @staticmethod
    def _build_metadata(
        review,
        vendor: Optional[VendorRecord],
    ) -> Dict[str, object]:

        metadata: Dict[str, object] = {
            "review_id": review.review_id,
            "vendor_id": review.vendor_id,
        }

        if review.rating is not None:
            metadata["rating"] = float(
                review.rating
            )

        if review.review_date is not None:
            metadata["review_date"] = (
                review.review_date.isoformat()
            )

        if vendor is not None:

            metadata["vendor_name"] = vendor.name

            if vendor.city:
                metadata["city"] = vendor.city

            if vendor.locality:
                metadata["locality"] = vendor.locality

            if vendor.category:
                metadata["category"] = vendor.category

            if vendor.average_rating is not None:
                metadata["average_rating"] = float(
                    vendor.average_rating
                )

            if vendor.review_count is not None:
                metadata["review_count"] = int(
                    vendor.review_count
                )

            if vendor.latitude is not None:
                metadata["latitude"] = float(
                    vendor.latitude
                )

            if vendor.longitude is not None:
                metadata["longitude"] = float(
                    vendor.longitude
                )

        return metadata


# =============================================================
# SINGLETON SERVICE
# =============================================================

@lru_cache
def get_embedding_service() -> EmbeddingService:

    return EmbeddingService(
        get_collection_manager()
    )
