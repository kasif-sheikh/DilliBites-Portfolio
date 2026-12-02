
from __future__ import annotations

from typing import List, Optional, Sequence

from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.vendors import VendorRepository
from app.services.llm_router import LLMRouterService


class RAGService:
    def __init__(
        self,
        llm_router_service: Optional[LLMRouterService] = None,
    ) -> None:
        self._llm_router_service = (
            llm_router_service or LLMRouterService()
        )

    async def generate_response(
        self,
        *,
        query: str,
        search_results: Sequence[object],
        session: Optional[AsyncSession] = None,
    ) -> str:
        context = await self._build_context(
            search_results,
            session,
        )

        prompt = (
            f"User query: {query}\n\n"
            f"Retrieved database information:\n{context}\n\n"
            "STRICT ANSWERING RULES:\n"
            "1. Use only information explicitly present in the "
            "retrieved database information above.\n"
            "2. Never introduce a food, vendor, price, rating, "
            "location, description, or availability status that "
            "is not explicitly present in the retrieved information.\n"
            "3. Never use your general knowledge to fill missing "
            "database information.\n"
            "4. Every recommended food must appear by name in the "
            "retrieved information.\n"
            "5. Every food price must match its retrieved price exactly.\n"
            "6. Never combine one vendor's food, price, rating, or "
            "location with another vendor.\n"
            "7. Respect all constraints in the user's question, "
            "including budget, vegetarian preference, and availability.\n"
            "8. Do not recommend an item that violates a stated "
            "price or dietary constraint.\n"
            "9. Do not claim that a food is popular or highly rated "
            "unless the retrieved information supports that claim.\n"
            "10. If the retrieved information is insufficient, "
            "say so clearly instead of guessing.\n"
            "11. Do not list additional menu items unless they "
            "are explicitly included in the retrieved information.\n"
            "12. Keep the answer concise and easy to understand.\n"
        )

        return self._llm_router_service.generate(
            prompt,
            system_prompt=(
                "You are a factual Delhi street-food discovery assistant. "
                "You are a database-grounded assistant, not a creative "
                "storyteller. Treat retrieved information as the only "
                "source of truth. Never fabricate, assume, or add "
                "unsupported details."
            ),
        )

    @staticmethod
    async def _build_context(
        search_results: Sequence[object],
        session: Optional[AsyncSession] = None,
    ) -> str:
        if not search_results:
            return "No relevant restaurant results found."

        lines: List[str] = []

        vendor_repo = (
            VendorRepository(session)
            if session is not None
            else None
        )

        for index, result in enumerate(
            search_results[:5],
            start=1,
        ):
            metadata = (
                getattr(result, "metadata", None)
                or {}
            )

            vendor_name = (
                metadata.get("vendor_name")
                or "Unknown vendor"
            )

            city = metadata.get("city")
            locality = metadata.get("locality")
            category = metadata.get("category")
            rating = metadata.get("rating")
            vendor_id = metadata.get("vendor_id")

            document = (
                getattr(result, "document", None)
                or ""
            )

            lines.append(
                f"{index}. Vendor: {vendor_name}"
            )

            if category:
                lines.append(
                    f"   Category: {category}"
                )

            if locality or city:
                location_parts = [
                    value
                    for value in (
                        locality,
                        city,
                    )
                    if value
                ]

                lines.append(
                    "   Location: "
                    + ", ".join(location_parts)
                )

            if rating is not None:
                lines.append(
                    f"   Rating: {rating}"
                )

            if vendor_id is not None:
                lines.append(
                    f"   Vendor ID: {vendor_id}"
                )

            if document:
                lines.append(
                    f"   Retrieved record: {document}"
                )

            if (
                vendor_repo is not None
                and vendor_id is not None
            ):
                try:
                    vendor = await vendor_repo.get_by_id(
                        int(vendor_id)
                    )

                    if vendor:
                        lines.append(
                            f"   Database Vendor Name: "
                            f"{vendor.name}"
                        )

                        if vendor.city:
                            lines.append(
                                f"   Database City: "
                                f"{vendor.city}"
                            )

                        if vendor.average_rating is not None:
                            lines.append(
                                f"   Database Rating: "
                                f"{vendor.average_rating}"
                            )

                        if vendor.review_count is not None:
                            lines.append(
                                f"   Review Count: "
                                f"{vendor.review_count}"
                            )

                        foods = await vendor_repo.get_foods(
                            vendor.vendor_id
                        )

                        if foods:
                            lines.append(
                                "   Complete Database Menu:"
                            )

                            for food in foods:
                                availability = (
                                    "Available"
                                    if food.is_available
                                    else "Unavailable"
                                )

                                veg = (
                                    "Vegetarian"
                                    if food.is_veg
                                    else "Non-vegetarian"
                                )

                                price = (
                                    f"Rs. {food.price:g}"
                                )

                                lines.append(
                                    f"     - {food.name}: "
                                    f"{price} "
                                    f"({veg}, {availability})"
                                )

                                if food.description:
                                    lines.append(
                                        f"       Description: "
                                        f"{food.description}"
                                    )

                except Exception as exc:
                    lines.append(
                        "   Menu information could not "
                        "be loaded."
                    )

                    print(
                        f"Failed to load vendor data: {exc}"
                    )

            lines.append("")

        return "\n".join(lines)
