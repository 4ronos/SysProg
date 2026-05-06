from django.db import models

class Material(models.Model):
    name = models.CharField(max_length=255)
    material_type = models.CharField(max_length=100)
    image = models.CharField(max_length=255, blank=True, null=True, default="picture.png")
    price = models.FloatField()
    stock_qty = models.IntegerField()
    min_qty = models.IntegerField()
    pack_qty = models.IntegerField()
    unit = models.CharField(max_length=20)

    class Meta:
        db_table = "materials"

    def __str__(self):
        return self.name


class Supplier(models.Model):
    name = models.CharField(max_length=255)
    supplier_type = models.CharField(max_length=100, blank=True, null=True)
    inn = models.CharField(max_length=32, blank=True, null=True)
    quality_rating = models.IntegerField(blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)

    class Meta:
        db_table = "suppliers"

    def __str__(self):
        return self.name


class MaterialSupplier(models.Model):
    material = models.ForeignKey(
        Material,
        on_delete=models.CASCADE,
        related_name="supplier_links",
    )
    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.CASCADE,
        related_name="material_links",
    )

    class Meta:
        db_table = "material_supplier"

    def __str__(self):
        return f"{self.material_id} -> {self.supplier_id}"
