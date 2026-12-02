import asyncio
from sqlalchemy import text

from app.database.session import SessionLocal


VENDORS = [
    {
        "name": "Delhi Darbar Biryani",
        "city": "Delhi",
        "locality": "Jama Masjid",
        "address": "Jama Masjid, Old Delhi",
        "lat": 28.6507,
        "lng": 77.2334,
        "foods": [
            (
                "Chicken Biryani",
                "Fragrant basmati rice cooked with chicken and aromatic spices",
                220,
                False,
            ),
            (
                "Mutton Biryani",
                "Rich mutton biryani with aromatic spices",
                280,
                False,
            ),
            (
                "Veg Biryani",
                "Aromatic rice with vegetables and Indian spices",
                160,
                True,
            ),
            (
                "Chicken Kebab",
                "Grilled chicken kebabs with traditional spices",
                180,
                False,
            ),
            (
                "Paneer Tikka",
                "Grilled paneer cubes with peppers and spices",
                170,
                True,
            ),
        ],
        "reviews": [
            (
                5,
                "Amazing biryani with excellent spices and generous portions.",
            ),
            (
                4,
                "Chicken biryani was tasty and filling.",
            ),
        ],
    },
    {
        "name": "Moti Mahal Deluxe",
        "city": "Delhi",
        "locality": "Daryaganj",
        "address": "Daryaganj, Central Delhi",
        "lat": 28.6469,
        "lng": 77.2410,
        "foods": [
            (
                "Butter Chicken",
                "Creamy tomato-based chicken curry",
                320,
                False,
            ),
            (
                "Dal Makhani",
                "Slow-cooked black lentils with butter and cream",
                220,
                True,
            ),
            (
                "Paneer Butter Masala",
                "Paneer cooked in rich tomato gravy",
                240,
                True,
            ),
            (
                "Garlic Naan",
                "Tandoori naan topped with garlic and butter",
                70,
                True,
            ),
            (
                "Tandoori Chicken",
                "Chicken marinated with yogurt and spices",
                300,
                False,
            ),
        ],
        "reviews": [
            (
                5,
                "Excellent butter chicken and authentic North Indian flavors.",
            ),
            (
                5,
                "Great food and very good service.",
            ),
        ],
    },
    {
        "name": "Rajinder Da Dhaba",
        "city": "Delhi",
        "locality": "Safdarjung",
        "address": "Safdarjung Enclave, New Delhi",
        "lat": 28.5665,
        "lng": 77.1955,
        "foods": [
            (
                "Chicken Tikka",
                "Char-grilled chicken pieces marinated in spices",
                240,
                False,
            ),
            (
                "Mutton Seekh Kebab",
                "Minced mutton kebabs cooked over charcoal",
                260,
                False,
            ),
            (
                "Paneer Tikka",
                "Tandoori paneer with onions and peppers",
                190,
                True,
            ),
            (
                "Dal Fry",
                "Yellow lentils tempered with Indian spices",
                140,
                True,
            ),
            (
                "Butter Naan",
                "Soft naan brushed with butter",
                60,
                True,
            ),
        ],
        "reviews": [
            (
                5,
                "One of the best places for affordable Delhi food.",
            ),
            (
                4,
                "Kebabs were delicious and reasonably priced.",
            ),
        ],
    },
    {
        "name": "Sita Ram Diwan Chand",
        "city": "Delhi",
        "locality": "Paharganj",
        "address": "Paharganj, New Delhi",
        "lat": 28.6428,
        "lng": 77.2150,
        "foods": [
            (
                "Chole Bhature",
                "Spicy chickpeas served with fluffy fried bhatura",
                90,
                True,
            ),
            (
                "Aloo Sabzi",
                "Spiced potato curry served with bhatura",
                80,
                True,
            ),
            (
                "Paneer Bhatura",
                "Bhatura served with paneer curry",
                130,
                True,
            ),
            (
                "Lassi",
                "Traditional chilled sweet yogurt drink",
                70,
                True,
            ),
            (
                "Halwa",
                "Traditional Indian semolina dessert",
                60,
                True,
            ),
        ],
        "reviews": [
            (
                5,
                "The chole bhature is outstanding.",
            ),
            (
                5,
                "Very popular breakfast spot with authentic taste.",
            ),
        ],
    },
    {
        "name": "Khan Chacha",
        "city": "Delhi",
        "locality": "Khan Market",
        "address": "Khan Market, New Delhi",
        "lat": 28.6001,
        "lng": 77.2270,
        "foods": [
            (
                "Chicken Seekh Roll",
                "Chicken seekh kebab wrapped in roomali roti",
                180,
                False,
            ),
            (
                "Mutton Seekh Roll",
                "Mutton seekh kebab wrapped in roomali roti",
                220,
                False,
            ),
            (
                "Paneer Roll",
                "Spiced paneer wrapped in roomali roti",
                150,
                True,
            ),
            (
                "Chicken Tikka Roll",
                "Chicken tikka with onions and chutney",
                190,
                False,
            ),
            (
                "Veg Roll",
                "Mixed vegetables wrapped in roomali roti",
                120,
                True,
            ),
        ],
        "reviews": [
            (
                5,
                "The rolls are delicious and full of flavor.",
            ),
            (
                4,
                "Great place for quick Mughlai food.",
            ),
        ],
    },
    {
        "name": "Momos Point Delhi",
        "city": "Delhi",
        "locality": "Lajpat Nagar",
        "address": "Lajpat Nagar Central Market, Delhi",
        "lat": 28.5702,
        "lng": 77.2360,
        "foods": [
            (
                "Veg Momos",
                "Steamed dumplings filled with seasoned vegetables",
                80,
                True,
            ),
            (
                "Chicken Momos",
                "Steamed dumplings filled with seasoned chicken",
                110,
                False,
            ),
            (
                "Tandoori Momos",
                "Momos grilled with smoky tandoori spices",
                130,
                False,
            ),
            (
                "Paneer Momos",
                "Steamed dumplings filled with spicy paneer",
                100,
                True,
            ),
            (
                "Fried Momos",
                "Crispy fried dumplings served with spicy chutney",
                120,
                True,
            ),
        ],
        "reviews": [
            (
                5,
                "Tandoori momos are spicy and delicious.",
            ),
            (
                4,
                "Good momos at reasonable prices.",
            ),
        ],
    },
    {
        "name": "South Indian Cafe",
        "city": "Delhi",
        "locality": "Connaught Place",
        "address": "Connaught Place, New Delhi",
        "lat": 28.6315,
        "lng": 77.2167,
        "foods": [
            (
                "Masala Dosa",
                "Crispy dosa filled with spiced potato masala",
                120,
                True,
            ),
            (
                "Plain Dosa",
                "Traditional crispy South Indian dosa",
                90,
                True,
            ),
            (
                "Idli Sambhar",
                "Soft steamed idlis served with sambhar",
                90,
                True,
            ),
            (
                "Vada Sambhar",
                "Crispy lentil vada with sambhar",
                100,
                True,
            ),
            (
                "Uttapam",
                "Thick rice pancake topped with vegetables",
                110,
                True,
            ),
        ],
        "reviews": [
            (
                5,
                "Excellent dosa and fresh sambhar.",
            ),
            (
                4,
                "Good vegetarian South Indian food.",
            ),
        ],
    },
    {
        "name": "Old Delhi Chaat Corner",
        "city": "Delhi",
        "locality": "Chandni Chowk",
        "address": "Chandni Chowk, Old Delhi",
        "lat": 28.6562,
        "lng": 77.2309,
        "foods": [
            (
                "Aloo Tikki",
                "Crispy potato patties served with chutneys",
                60,
                True,
            ),
            (
                "Papdi Chaat",
                "Crispy papdi topped with yogurt and chutneys",
                80,
                True,
            ),
            (
                "Dahi Bhalla",
                "Soft lentil dumplings with yogurt and chutneys",
                90,
                True,
            ),
            (
                "Golgappa",
                "Crispy puris filled with spicy tangy water",
                50,
                True,
            ),
            (
                "Raj Kachori",
                "Large crispy kachori filled with chutneys and yogurt",
                100,
                True,
            ),
        ],
        "reviews": [
            (
                5,
                "Fantastic street food and very authentic flavors.",
            ),
            (
                5,
                "Golgappa and aloo tikki were excellent.",
            ),
        ],
    },
    {
        "name": "Delhi Paratha House",
        "city": "Delhi",
        "locality": "Chandni Chowk",
        "address": "Paranthe Wali Gali, Chandni Chowk",
        "lat": 28.6548,
        "lng": 77.2301,
        "foods": [
            (
                "Aloo Paratha",
                "Stuffed flatbread with spiced potato filling",
                80,
                True,
            ),
            (
                "Paneer Paratha",
                "Stuffed flatbread with seasoned paneer",
                100,
                True,
            ),
            (
                "Gobi Paratha",
                "Stuffed flatbread with spiced cauliflower",
                90,
                True,
            ),
            (
                "Mix Paratha",
                "Paratha stuffed with mixed vegetables",
                110,
                True,
            ),
            (
                "Rabri",
                "Thickened sweetened milk dessert",
                100,
                True,
            ),
        ],
        "reviews": [
            (
                5,
                "Great parathas with lots of filling.",
            ),
            (
                4,
                "Traditional Delhi breakfast experience.",
            ),
        ],
    },
    {
        "name": "Delhi Dessert House",
        "city": "Delhi",
        "locality": "Karol Bagh",
        "address": "Karol Bagh, New Delhi",
        "lat": 28.6514,
        "lng": 77.1907,
        "foods": [
            (
                "Gulab Jamun",
                "Soft milk-solid dumplings soaked in sugar syrup",
                70,
                True,
            ),
            (
                "Jalebi",
                "Crispy spiral sweets soaked in sugar syrup",
                60,
                True,
            ),
            (
                "Rasmalai",
                "Soft paneer dumplings served in sweet milk",
                100,
                True,
            ),
            (
                "Kheer",
                "Creamy rice pudding with cardamom",
                80,
                True,
            ),
            (
                "Gajar Ka Halwa",
                "Carrot dessert cooked with milk and sugar",
                100,
                True,
            ),
        ],
        "reviews": [
            (
                5,
                "Fresh and delicious traditional sweets.",
            ),
            (
                4,
                "Good variety of Indian desserts.",
            ),
        ],
    },
]


async def get_category_id(session, category_name):
    """
    Get an existing category or create it if it doesn't exist.
    """

    result = await session.execute(
        text("""
            SELECT id
            FROM categories
            WHERE LOWER(name) = LOWER(:name)
            LIMIT 1
        """),
        {
            "name": category_name
        },
    )

    row = result.first()

    if row:
        return row[0]

    slug = category_name.lower().replace(" ", "-")

    result = await session.execute(
        text("""
            INSERT INTO categories
            (
                name,
                slug
            )
            VALUES
            (
                :name,
                :slug
            )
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
    Get an existing user.

    The user is used as:
    - vendor owner
    - review author

    This prevents NULL user_id and avoids hard-coding
    owner_id = 1.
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
            "Please create at least one user before running "
            "seed/_data.py."
        )

    return row[0]

async def seed():
    async with SessionLocal() as session:

        print("")
        print("Starting bulk data insertion...")
        print("")

        # ---------------------------------------------------------
        # 1. GET AN EXISTING USER
        # ---------------------------------------------------------
        result = await session.execute(
            text("""
                SELECT id
                FROM users
                WHERE deleted_at IS NULL
                ORDER BY id
                LIMIT 1
            """)
        )

        user_row = result.first()

        if not user_row:
            print("ERROR: No user exists in the users table.")
            print("Please create at least one user before running the seed.")
            return

        user_id = user_row[0]

        print(f"Using existing user ID: {user_id}")

        # ---------------------------------------------------------
        # 2. GET / CREATE CATEGORY
        # ---------------------------------------------------------
        category_id = await get_category_id(session, "Indian Food")

        print(f"Using category ID: {category_id}")
        print("")

        # ---------------------------------------------------------
        # 3. INSERT VENDORS, FOODS AND REVIEWS
        # ---------------------------------------------------------
        for vendor in VENDORS:

            # -----------------------------------------------------
            # FIND EXISTING VENDOR
            # -----------------------------------------------------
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
                }
            )

            row = result.first()

            # -----------------------------------------------------
            # CREATE VENDOR IF IT DOES NOT EXIST
            # -----------------------------------------------------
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
                        "owner_id": user_id,
                        "name": vendor["name"],
                        "city": vendor["city"],
                        "address": vendor["address"],
                        "latitude": vendor["lat"],
                        "longitude": vendor["lng"],
                    }
                )

                vendor_id = result.scalar_one()

                print(
                    f"Added vendor: {vendor['name']} "
                    f"(ID: {vendor_id})"
                )

            # -----------------------------------------------------
            # INSERT FOODS
            # -----------------------------------------------------
            for food_name, description, price, is_veg in vendor["foods"]:

                result = await session.execute(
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
                    }
                )

                food_row = result.first()

                if food_row:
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
                    }
                )

                print(f"  Added food: {food_name}")

            # -----------------------------------------------------
            # INSERT REVIEWS
            #
            # IMPORTANT:
            # Your database has:
            #
            # UNIQUE(user_id, vendor_id)
            #
            # Therefore one user can have ONLY ONE review
            # for a particular vendor.
            #
            # We check before inserting.
            # -----------------------------------------------------
            for rating, review_text in vendor["reviews"]:

                result = await session.execute(
                    text("""
                        SELECT id
                        FROM reviews
                        WHERE user_id = :user_id
                          AND vendor_id = :vendor_id
                        LIMIT 1
                    """),
                    {
                        "user_id": user_id,
                        "vendor_id": vendor_id,
                    }
                )

                review_row = result.first()

                if review_row:
                    print(
                        f"  Review already exists "
                        f"for user {user_id}; skipping {rating}/5"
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
                        "user_id": user_id,
                        "rating": rating,
                        "review_text": review_text,
                    }
                )

                print(f"  Added review: {rating}/5")

                # -------------------------------------------------
                # IMPORTANT:
                # Because the database allows only ONE review
                # per user/vendor, stop after inserting one.
                # -------------------------------------------------
                break

            # -----------------------------------------------------
            # UPDATE VENDOR RATING / REVIEW COUNT
            # -----------------------------------------------------
            await session.execute(
                text("""
                    UPDATE vendors
                    SET
                        avg_rating = COALESCE(
                            (
                                SELECT AVG(rating)
                                FROM reviews
                                WHERE reviews.vendor_id = vendors.id
                            ),
                            0
                        ),
                        review_count = (
                            SELECT COUNT(*)
                            FROM reviews
                            WHERE reviews.vendor_id = vendors.id
                        ),
                        updated_at = NOW()
                    WHERE id = :vendor_id
                """),
                {
                    "vendor_id": vendor_id
                }
            )

            print("")

        # ---------------------------------------------------------
        # 4. COMMIT EVERYTHING
        # ---------------------------------------------------------
        await session.commit()

        print("")
        print("==========================================")
        print("BULK DATA INSERTION COMPLETE")
        print("==========================================")
        print("")
        print("Vendors, foods and reviews are ready.")
        print("")


if __name__ == "__main__":
    asyncio.run(seed())