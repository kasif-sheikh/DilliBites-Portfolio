
import re
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from pydantic import Field

from app.config.settings import Settings, get_settings
from app.schemas.api import APIModel, APIResponse
from app.schemas.location import UserLocation
from app.schemas.semantic_search import SemanticSearchFilters
from app.services.rag import RAGService
from app.services.semantic_search import (
    SemanticSearchService,
    get_semantic_search_service,
)

router = APIRouter(prefix="/rag", tags=["rag"])


def extract_food_filters(
    query: str,
) -> Optional[SemanticSearchFilters]:
    filters = {
        "document_type": "food",
    }

    query_lower = query.lower()

    # Vegetarian / non-vegetarian preference
    if re.search(
        r"\b(non[- ]?veg|non[- ]?vegetarian)\b",
        query_lower,
    ):
        filters["is_veg"] = False
    elif re.search(
        r"\b(veg|vegetarian)\b",
        query_lower,
    ):
        filters["is_veg"] = True

    # Maximum price
    price_match = re.search(
        r"\b(?:under|below|less than|up to|upto|within|at most)"
        r"\s*(?:rs\.?|₹)?\s*([\d,]+)",
        query_lower,
    )

    if price_match:
        filters["max_price"] = float(
            price_match.group(1).replace(",", "")
        )

    # Availability
    if re.search(r"\b(available|in stock)\b", query_lower):
        filters["is_available"] = True

    return SemanticSearchFilters(**filters)


class RAGRequest(APIModel):
    query: str = Field(min_length=1, max_length=500)
    top_k: int = Field(default=3, ge=1, le=20)
    location: Optional[UserLocation] = None
    collection_name: Optional[str] = None


@router.post("/chat", response_model=APIResponse[dict])
async def rag_chat(
    payload: RAGRequest,
    settings: Settings = Depends(get_settings),
    search_service: SemanticSearchService = Depends(
        get_semantic_search_service
    ),
) -> APIResponse[dict]:

    # Get the configured ChromaDB collection
    allowed_collection = settings.chroma_collection_name

    # Temporary debugging
    print("===== RAG DEBUG =====")
    print("Payload collection:", repr(payload.collection_name))
    print("Allowed collection:", repr(allowed_collection))
    print("Chroma directory:", repr(settings.chroma_persist_directory))
    print("=====================")

    # Validate collection name if the client explicitly sends one
    if (
        payload.collection_name is not None
        and payload.collection_name != allowed_collection
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid collection_name.",
        )

    # Extract filters from the user's natural-language question
    food_filters = extract_food_filters(payload.query)

    print("Applied food filters:", food_filters.model_dump(exclude_none=True))

    # Perform filtered semantic search
    search_results = search_service.search(
        query=payload.query,
        top_k=payload.top_k,
        collection_name=allowed_collection,
        filters=food_filters,
        location=payload.location,
    )

    # Generate RAG response
    response_text = await RAGService().generate_response(
        query=payload.query,
        search_results=search_results,
    )

    # Prepare context for the API response
    context = [
        {
            "vendor_name": (result.metadata or {}).get("vendor_name"),
            "document": result.document,
        }
        for result in search_results[:3]
    ]

    return APIResponse(
        data={
            "response": response_text,
            "context": context,
        }
    )
