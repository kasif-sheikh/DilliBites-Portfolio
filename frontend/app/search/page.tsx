"use client";

import { useEffect, useState, Suspense } from "react";
import { useSearchParams } from "next/navigation";
import Navbar from "@/components/navbar";
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";
import { aiApi } from "@/lib/api";
import { Search as SearchIcon, MapPin, IndianRupee, Sparkles } from "lucide-react";

interface AIResult {
  record_id?: string;
  distance?: number;
  semantic_similarity?: number;
  distance_km?: number | null;
  document?: string;
  metadata?: {
    address?: string;
    category?: string;
    city?: string;
    document_type?: string;
    food_id?: number;
    food_name?: string;
    is_available?: boolean;
    is_veg?: boolean;
    price?: number;
    vendor_id?: number;
    vendor_name?: string;
    semantic_similarity?: number;
  };
}

interface AISearchResponse {
  success: boolean;
  message: string;
  data?: {
    success?: boolean;
    data?: {
      results?: AIResult[];
    };
  };
}

function SearchResults() {
  const searchParams = useSearchParams();

  const initialQuery = searchParams.get("q") ?? "";

  const [query, setQuery] = useState(initialQuery);
  const [input, setInput] = useState(initialQuery);
  const [results, setResults] = useState<AIResult[]>([]);
  const [loading, setLoading] = useState(false);

  async function performSearch(searchQuery: string) {
    const cleanQuery = searchQuery.trim();

    if (!cleanQuery) {
      setResults([]);
      return;
    }

    setLoading(true);

    try {
      const response = await aiApi.post<AISearchResponse>("/ai/search", {
        query: cleanQuery,
      });

      console.log("AI SEARCH RESPONSE:", response);

      const aiResults =
        response?.data?.data?.results ?? [];

      setResults(aiResults);
    } catch (error) {
      console.error("AI Search error:", error);
      setResults([]);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    if (initialQuery) {
      performSearch(initialQuery);
    }
  }, [initialQuery]);

  function handleSearch(e: React.FormEvent) {
    e.preventDefault();

    const cleanQuery = input.trim();

    if (!cleanQuery) return;

    setQuery(cleanQuery);
    performSearch(cleanQuery);
  }

  return (
    <>
      <form onSubmit={handleSearch} className="flex gap-2 mb-8">
        <div className="relative flex-1">
          <SearchIcon className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground" />

          <Input
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Search food, vendors, areas..."
            className="pl-10 h-12"
          />
        </div>

        <Button
          type="submit"
          size="lg"
          className="h-12"
          disabled={loading || !input.trim()}
        >
          <SearchIcon className="h-4 w-4 mr-2" />
          Search
        </Button>
      </form>

      {loading ? (
        <div className="space-y-4">
          <div className="flex items-center gap-2 text-sm text-muted-foreground">
            <Sparkles className="h-4 w-4 animate-pulse text-primary" />
            DilliBites AI is finding the best matches...
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
            {Array.from({ length: 6 }).map((_, i) => (
              <div
                key={i}
                className="h-56 rounded-2xl bg-muted animate-pulse"
              />
            ))}
          </div>
        </div>
      ) : query && results.length === 0 ? (
        <div className="text-center py-20 text-muted-foreground">
          <SearchIcon className="h-12 w-12 mx-auto mb-4 opacity-30" />

          <p className="text-lg font-medium">
            No AI results for "{query}"
          </p>

          <p className="text-sm mt-2">
            Try another food, vendor, or location.
          </p>
        </div>
      ) : results.length > 0 ? (
        <>
          <div className="flex items-center gap-2 mb-4">
            <Sparkles className="h-4 w-4 text-primary" />

            <p className="text-sm text-muted-foreground">
              {results.length} AI results for "{query}"
            </p>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
            {results.map((result, index) => {
              const metadata = result.metadata;

              return (
                <div
                  key={result.record_id ?? index}
                  className="rounded-2xl border border-border bg-card p-5 shadow-sm hover:shadow-md hover:border-primary/30 transition-all"
                >
                  <div className="flex items-start justify-between gap-3 mb-3">
                    <div>
                      <h2 className="font-heading font-bold text-lg">
                        {metadata?.food_name ||
                          metadata?.vendor_name ||
                          "Food Result"}
                      </h2>

                      {metadata?.vendor_name && (
                        <p className="text-sm text-primary font-medium mt-1">
                          {metadata.vendor_name}
                        </p>
                      )}
                    </div>

                    <div className="flex items-center gap-1 text-xs rounded-full bg-primary/10 text-primary px-2 py-1">
                      <Sparkles className="h-3 w-3" />

                      {Math.round(
                        (result.semantic_similarity ?? 0) * 100
                      )}
                      %
                    </div>
                  </div>

                  {metadata?.price !== undefined && (
                    <div className="flex items-center gap-1 text-sm font-semibold mb-2">
                      <IndianRupee className="h-4 w-4" />
                      {metadata.price}
                    </div>
                  )}

                  {metadata?.address && (
                    <div className="flex items-start gap-2 text-sm text-muted-foreground mb-3">
                      <MapPin className="h-4 w-4 mt-0.5 shrink-0" />

                      <span>{metadata.address}</span>
                    </div>
                  )}

                  <div className="flex flex-wrap gap-2 mb-3">
                    {metadata?.category && (
                      <span className="text-xs rounded-full bg-muted px-2 py-1">
                        {metadata.category}
                      </span>
                    )}

                    {metadata?.is_veg !== undefined && (
                      <span className="text-xs rounded-full bg-muted px-2 py-1">
                        {metadata.is_veg ? "Vegetarian" : "Non-Vegetarian"}
                      </span>
                    )}

                    {metadata?.is_available !== undefined && (
                      <span className="text-xs rounded-full bg-muted px-2 py-1">
                        {metadata.is_available
                          ? "Available"
                          : "Unavailable"}
                      </span>
                    )}
                  </div>

                  {result.document && (
                    <p className="text-sm text-muted-foreground leading-relaxed line-clamp-4">
                      {result.document}
                    </p>
                  )}
                </div>
              );
            })}
          </div>
        </>
      ) : (
        <div className="text-center py-20 text-muted-foreground">
          <SearchIcon className="h-12 w-12 mx-auto mb-4 opacity-30" />

          <p>Search for food using natural language.</p>

          <p className="text-sm mt-2">
            Example: "best chicken biryani in Delhi"
          </p>
        </div>
      )}
    </>
  );
}

export default function SearchPage() {
  return (
    <div className="flex flex-col min-h-screen">
      <Navbar />

      <div className="mx-auto max-w-5xl w-full px-4 py-8">
        <div className="flex items-center gap-3 mb-2">
          <Sparkles className="h-6 w-6 text-primary" />

          <h1 className="font-heading text-3xl font-bold text-foreground">
            AI Search
          </h1>
        </div>

        <p className="text-muted-foreground mb-6">
          Find food using natural language and semantic AI search.
        </p>

        <Suspense>
          <SearchResults />
        </Suspense>
      </div>
    </div>
  );
}