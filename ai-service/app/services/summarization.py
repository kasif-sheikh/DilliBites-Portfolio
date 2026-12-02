from __future__ import annotations

from typing import Optional, Sequence, Tuple

from app.database.session import SessionLocal
from app.repositories.reviews import ReviewRecord, ReviewRepository
from app.services.llm_router import LLMRouterService


class ReviewSummarizationService:
    def __init__(
        self,
        llm_router_service: Optional[LLMRouterService] = None,
    ) -> None:
        self._llm_router_service = (
            llm_router_service or LLMRouterService()
        )

    async def summarize_vendor_reviews(
        self,
        *,
        vendor_id: int,
        limit: int = 10,
    ) -> Tuple[str, int]:

        async with SessionLocal() as session:
            repository = ReviewRepository(session)

            reviews = await repository.get_by_vendor_id(
                vendor_id,
                limit=limit,
            )

        actual_review_count = len(reviews)

        if not reviews:
            return (
                "No review text is available for this vendor yet.",
                0,
            )

        prompt = self._build_prompt(reviews)

        result = self._llm_router_service.generate(
            prompt,
            system_prompt=(
                "You are a food review summarization assistant. "
                "Summarize customer reviews briefly and clearly. "
                "Return ONLY plain text, not JSON, not a Python dictionary, "
                "and not a structured object."
            ),
        )

        if result is None:
            return (
                "Unable to generate a review summary.",
                actual_review_count,
            )

        if isinstance(result, str):
            result = result.strip()

            if result:
                return result, actual_review_count

            return (
                "Unable to generate a review summary.",
                actual_review_count,
            )

        if isinstance(result, dict):
            for key in ("response", "summary", "text", "content"):
                value = result.get(key)

                if isinstance(value, str) and value.strip():
                    return value.strip(), actual_review_count

        return str(result).strip(), actual_review_count

    @staticmethod
    def _build_prompt(
        reviews: Sequence[ReviewRecord],
    ) -> str:

        snippets = []

        for review in reviews[:8]:
            text = (review.review_text or "").strip()

            if text:
                rating = (
                    f"Rating: {review.rating}/5. "
                    if review.rating is not None
                    else ""
                )

                snippets.append(
                    f"- {rating}{text}"
                )

        if not snippets:
            return (
                "There are no review texts available. "
                "Return a short statement saying that no review text "
                "is available."
            )

        joined = "\n".join(snippets)

        return (
            "Summarize the following customer food reviews in 2 short "
            "sentences.\n"
            "Mention the main positive points and any complaints if "
            "they exist.\n"
            "Return ONLY the summary as plain text.\n\n"
            f"{joined}"
        )