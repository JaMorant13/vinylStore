from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    pass


class Artist(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Genre(models.Model):
    name = models.CharField(max_length=20)

    def __str__(self):
        return self.name


class Item(models.Model):
    title = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    amount = models.IntegerField()
    artist = models.ForeignKey(Artist, on_delete=models.PROTECT, null=True, blank=True)
    genre = models.ManyToManyField(Genre, related_name='items')
    image = models.ImageField(upload_to='images/', blank=True, default='images/default.png')

    def __str__(self):
        return self.title


class ShoppingCartItem(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.item.title} x {self.quantity} (User: {self.user.username})"


class Cart(models.Model):
    name = models.CharField(max_length=50)
