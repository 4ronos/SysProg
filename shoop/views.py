from django.db.models import OuterRef, Subquery
from django.shortcuts import render

from .models import Material, MaterialSupplier


def catalog(request):
    qs = Material.objects.all()

    supplier_links = MaterialSupplier.objects.filter(material_id=OuterRef("pk")).select_related("supplier")
    best_supplier = supplier_links.order_by("-supplier__quality_rating", "supplier__name")
    qs = qs.annotate(
        supplier_name=Subquery(best_supplier.values("supplier__name")[:1]),
        supplier_quality=Subquery(best_supplier.values("supplier__quality_rating")[:1]),
    )

    search = request.GET.get("q", "").strip()
    material_type = request.GET.get("type", "").strip()
    supplier = request.GET.get("supplier", "").strip()
    in_stock = request.GET.get("in_stock", "").strip()
    min_price = request.GET.get("min_price", "").strip()
    max_price = request.GET.get("max_price", "").strip()
    sort = request.GET.get("sort", "name")

    if search:
        qs = qs.filter(name__icontains=search)
    if material_type:
        qs = qs.filter(material_type=material_type)
    if supplier:
        qs = qs.filter(supplier_name=supplier)
    if in_stock == "1":
        qs = qs.filter(stock_qty__gt=0)
    if min_price:
        try:
            qs = qs.filter(price__gte=float(min_price))
        except ValueError:
            pass
    if max_price:
        try:
            qs = qs.filter(price__lte=float(max_price))
        except ValueError:
            pass

    sort_map = {
        "name": "name",
        "-name": "-name",
        "price": "price",
        "-price": "-price",
        "stock": "stock_qty",
        "-stock": "-stock_qty",
    }
    qs = qs.order_by(sort_map.get(sort, "name"))

    context = {
        "materials": qs,
        "types": Material.objects.order_by("material_type").values_list("material_type", flat=True).distinct(),
        "suppliers": MaterialSupplier.objects.select_related("supplier")
        .order_by("supplier__name")
        .values_list("supplier__name", flat=True)
        .distinct(),
        "filters": {
            "q": search,
            "type": material_type,
            "supplier": supplier,
            "in_stock": in_stock,
            "min_price": min_price,
            "max_price": max_price,
            "sort": sort,
        },
    }
    return render(request, "shoop/catalog.html", context)
