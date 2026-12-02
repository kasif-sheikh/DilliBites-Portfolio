const { PrismaClient } = require("@prisma/client");

const prisma = new PrismaClient();

async function main() {
  const links = [
    { vendorId: 18, categoryId: 8 },
    { vendorId: 9, categoryId: 6 },
    { vendorId: 10, categoryId: 3 },
    { vendorId: 11, categoryId: 3 },
    { vendorId: 12, categoryId: 3 },
    { vendorId: 13, categoryId: 7 },
    { vendorId: 14, categoryId: 4 },
    { vendorId: 15, categoryId: 2 },
    { vendorId: 16, categoryId: 5 },
    { vendorId: 17, categoryId: 3 },
    { vendorId: 1, categoryId: 5 }
  ];

  const result = await prisma.vendorCategory.createMany({
    data: links,
    skipDuplicates: true
  });

  console.log("New category links inserted:", result.count);

  const verified = await prisma.vendorCategory.findMany({
    where: { vendorId: { in: links.map(x => x.vendorId) } },
    include: {
      vendor: { select: { name: true } },
      category: { select: { name: true } }
    },
    orderBy: { vendorId: "asc" }
  });

  console.table(verified.map(x => ({
    Vendor: x.vendor.name,
    Category: x.category.name
  })));
}

main()
  .catch(error => {
    console.error(error);
    process.exitCode = 1;
  })
  .finally(() => prisma.$disconnect());
