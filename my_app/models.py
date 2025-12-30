from django.db import models
import uuid


class BaseClass(models.Model):
    uuid = models.SlugField(unique=True, default=uuid.uuid4)
    active_status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Product(BaseClass):
    product_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to="products/")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Product"
        verbose_name_plural = "Products"
        ordering = ["-product_id"]





# # ------------------------------------------------------------------
# #  CART ITEM MODEL (User + Session support)
# # ------------------------------------------------------------------
# class CartItem(models.Model):
#     """
#     One line item in the shopping cart.
#     - Logged-in user → `user` is set
#     - Guest user → `session_key` is set
#     """
#     user = models.ForeignKey(
#         User,
#         on_delete=models.CASCADE,
#         null=True,
#         blank=True,
#         related_name="cart_items"
#     )
#     session_key = models.CharField(max_length=40, null=True, blank=True)

#     product = models.ForeignKey(Product, on_delete=models.CASCADE)
#     quantity = models.PositiveIntegerField(
#         default=1,
#         validators=[MinValueValidator(1)]
#     )
#     added_at = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         unique_together = ('user', 'product', 'session_key')  # No duplicates
#         indexes = [
#             models.Index(fields=['user']),
#             models.Index(fields=['session_key']),
#             models.Index(fields=['product']),
#         ]
#         ordering = ['-added_at']

#     def __str__(self):
#         owner = self.user.username if self.user else f"Guest-{self.session_key[:8]}"
#         return f"{self.quantity} × {self.product.name} ({owner})"

#     def total_price(self):
#         """Decimal-safe total for this cart item"""
#         return Decimal(self.quantity) * self.product.price


