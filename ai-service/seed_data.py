async def get_category_id(session, category_name):
    result = await session.execute(
        text("""
            SELECT id
            FROM categories
            WHERE LOWER(name) = LOWER(:name)
            LIMIT 1
        """),
        {"name": category_name},
    )

    row = result.first()

    if row:
        return row[0]

    slug = category_name.lower().replace(" ", "-")

    result = await session.execute(
        text("""
            INSERT INTO categories (name, slug)
            VALUES (:name, :slug)
            RETURNING id
        """),
        {
            "name": category_name,
            "slug": slug,
        },
    )

    return result.scalar_one()


async def get_seed_user_id(session):
    """
    Get an existing user to use as:
    - vendor owner
    - review author

    This avoids hard-coding user_id = 1.
    """

    result = await session.execute(
        text("""
            SELECT id
            FROM users
            ORDER BY id
            LIMIT 1
        """)
    )

    row = result.first()

    if not row:
        raise RuntimeError(
            "No users exist in the database. "
            "Create at least one user before running seed_data.py."
        )

    return row[0]


async def seed():
    async with SessionLocal() as session:

        print("Starting bulk data insertion...")

        # Get one valid existing user.
        seed_user_id = await get_seed_user_id(session)

        print(f"Using existing user ID: {seed_user_id}")

        # Get/create category once.
        category_id = await get_category_id(
            session,
            "Indian Food"
        )

        print(f"Using category ID: {category_id}")

        for vendor in VENDORS:

            # --------------------------------------------------
            # VENDOR
            # --------------------------------------------------

            result = await session.execute(
                text("""
                    SELECT id
                    FROM vendors
                    WHERE LOWER(name) = LOWER(:name)
                      AND deleted_at IS NULL
                    LIMIT 1
                """),
                {
                    "name": vendor["name"]
                },
            )

            row = result.first()

            if row:
                vendor_id = row[0]

                print(
                    f"Existing vendor: {vendor['name']} "
                    f"(ID: {vendor_id})"
                )

            else:

                result = await session.execute(
                    text("""
                        INSERT INTO vendors
                        (
                            owner_id,
                            name,
                            city,
                            address,
                            latitude,
                            longitude,
                            is_active,
                            avg_rating,
                            review_count,
                            created_at,
                            updated_at
                        )
                        VALUES
                        (
                            :owner_id,
                            :name,
                            :city,
                            :address,
                            :latitude,
                            :longitude,
                            TRUE,
                            0,
                            0,
                            NOW(),
                            NOW()
                        )
                        RETURNING id
                    """),
                    {
                        "owner_id": seed_user_id,
                        "name": vendor["name"],
                        "city": vendor["city"],
                        "address": vendor["address"],
                        "latitude": vendor["lat"],
                        "longitude": vendor["lng"],
                    },
                )

                vendor_id = result.scalar_one()

                print(
                    f"Added vendor: {vendor['name']} "
                    f"(ID: {vendor_id})"
                )

            # --------------------------------------------------
            # FOODS
            # --------------------------------------------------

            for food_name, description, price, is_veg in vendor["foods"]:

                exists = await session.execute(
                    text("""
                        SELECT id
                        FROM foods
                        WHERE vendor_id = :vendor_id
                          AND LOWER(name) = LOWER(:name)
                          AND deleted_at IS NULL
                        LIMIT 1
                    """),
                    {
                        "vendor_id": vendor_id,
                        "name": food_name,
                    },
                )

                if exists.first():
                    print(
                        f"  Food already exists: {food_name}"
                    )
                    continue

                await session.execute(
                    text("""
                        INSERT INTO foods
                        (
                            vendor_id,
                            category_id,
                            name,
                            description,
                            price,
                            is_available,
                            is_veg,
                            created_at,
                            updated_at
                        )
                        VALUES
                        (
                            :vendor_id,
                            :category_id,
                            :name,
                            :description,
                            :price,
                            TRUE,
                            :is_veg,
                            NOW(),
                            NOW()
                        )
                    """),
                    {
                        "vendor_id": vendor_id,
                        "category_id": category_id,
                        "name": food_name,
                        "description": description,
                        "price": price,
                        "is_veg": is_veg,
                    },
                )

                print(f"  Added food: {food_name}")

            # --------------------------------------------------
            # REVIEWS
            # --------------------------------------------------

            for rating, review_text in vendor["reviews"]:

                # Prevent duplicate review text for same vendor/user.
                existing_review = await session.execute(
                    text("""
                        SELECT id
                        FROM reviews
                        WHERE vendor_id = :vendor_id
                          AND user_id = :user_id
                          AND text = :review_text
                        LIMIT 1
                    """),
                    {
                        "vendor_id": vendor_id,
                        "user_id": seed_user_id,
                        "review_text": review_text,
                    },
                )

                if existing_review.first():
                    print(
                        f"  Review already exists: "
                        f"{review_text[:40]}..."
                    )
                    continue

                await session.execute(
                    text("""
                        INSERT INTO reviews
                        (
                            vendor_id,
                            user_id,
                            rating,
                            text,
                            created_at,
                            updated_at
                        )
                        VALUES
                        (
                            :vendor_id,
                            :user_id,
                            :rating,
                            :review_text,
                            NOW(),
                            NOW()
                        )
                    """),
                    {
                        "vendor_id": vendor_id,
                        "user_id": seed_user_id,
                        "rating": rating,
                        "review_text": review_text,
                    },
                )

                print(
                    f"  Added review: {rating}/5"
                )

        # --------------------------------------------------
        # COMMIT
        # --------------------------------------------------

        await session.commit()

        print("")
        print("===================================")
        print("BULK DATA INSERTION COMPLETE")
        print("===================================")
        print("")
        print("Vendors, foods and reviews seeded successfully.")
        print("")


if __name__ == "__main__":
    asyncio.run(seed())