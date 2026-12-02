const { PrismaClient } = require("@prisma/client");

const prisma = new PrismaClient();

async function main() {
  console.log("\n===== VENDORS =====");

  const vendors = await prisma.vendor.findMany({
    select: {
      id: true,
      name: true,
      city: true,
      address: true,
      avgRating: true,
      reviewCount: true,
    },
  });

  console.table(vendors);

  console.log("\n===== FOODS =====");

  const foods = await prisma.food.findMany({
    select: {
      id: true,
      name: true,
      price: true,
      vendorId: true,
      isVeg: true,
    },
  });

  console.table(foods);

  console.log("\n===== REVIEWS =====");

  const reviews = await prisma.review.findMany({
    select: {
      id: true,
      vendorId: true,
      rating: true,
      text: true,
    },
  });

  console.table(reviews);

  console.log("\n===== CATEGORIES =====");

  const categories = await prisma.category.findMany({
    select: {
      id: true,
      name: true,
      slug: true,
    },
  });

  console.table(categories);
}

main()
  .catch((error) => {
    console.error("DATABASE ERROR:");
    console.error(error);
    process.exit(1);
  })
  .finally(async () => {
    await prisma.$disconnect();
  });