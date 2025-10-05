from django.db.models import (
    Model, 
    CharField, 
    TextField, 
    DateTimeField,
    DecimalField, 
    IntegerField, 
    ForeignKey, 
    ManyToManyField,
    BooleanField,
    PROTECT,
    RESTRICT,
    SET_NULL,
    DO_NOTHING,
    SET_DEFAULT,

)
from django.contrib.auth.models import User

from apps.catalogs.models import Restaurant, MenuItem

class Address(Model):
    """
    Address database(table) model
    """

    NAME_MAX_LEN = 100
    user = ForeignKey(to=User, on_delete=PROTECT)
    name = CharField(max_length=NAME_MAX_LEN)
    city = CharField(max_length=NAME_MAX_LEN)
    postal_code = CharField(max_length=NAME_MAX_LEN)


class Order(Model):
    """
    Order database(table) model
    """
    NAME_MAX_LEN = 100
    STATUS_NEW = 1
    STATUS_NEW_LABEL = "New"
    STATUS_CONFIRMED = 2
    STATUS_CONFIRMED_LABEL = "Confirmed"
    STATUS_DELIVERING = 3
    STATUS_DELIVERING_LABEL = "Delivering"
    STATUS_DONE = 4
    STATUS_DONE_LABEL = "Done"
    STATUS_CHOICES = {
        STATUS_NEW : STATUS_NEW_LABEL,
        STATUS_CONFIRMED : STATUS_CONFIRMED_LABEL,
        STATUS_DELIVERING : STATUS_DELIVERING_LABEL,
        STATUS_DONE : STATUS_DONE_LABEL,
    }

    user = ForeignKey(to=User, on_delete=PROTECT)
    restaurant = ForeignKey(to=Restaurant, on_delete=PROTECT)
    address = ForeignKey(to=Address, on_delete=PROTECT)
    status = CharField(
        max_length=NAME_MAX_LEN,
        default=STATUS_NEW,
        choices=STATUS_CHOICES
    )
    total = CharField(max_length=NAME_MAX_LEN)
    created_at = DateTimeField(
        auto_now_add=True
    )
    updated_at = DateTimeField(
        auto_now=True
    )
    deleted_at = DateTimeField(
        null=True,
        blank=True,
    )

class PromoCode(Model):
    """
    Promo code database(table) model
    """

    NAME_MAX_LEN = 100
    code = CharField(max_length=NAME_MAX_LEN)

class OrderItem(Model):
    """
    OrderMenuItem database(table) model
    """

    NAME_MAX_LEN = 100

    order = ForeignKey(to=Order, on_delete=PROTECT)
    menu_item = ForeignKey(to=MenuItem, on_delete=PROTECT)
    item_name = CharField(max_length=NAME_MAX_LEN)
    item_price = DecimalField(max_digits=10, decimal_places=2)
    quantity = IntegerField

class OrderItemOption(Model):
    """
    OrderMenuItemOption database(table) model
    """

    NAME_MAX_LEN = 100

    order_item = ForeignKey(to=OrderItem, on_delete=PROTECT)
    option_name = CharField(max_length=NAME_MAX_LEN)
    price_delta = DecimalField(max_digits=10, decimal_places=2)



class OrderPromo(Model):
    """
    OrderPromo database(table) model
    """

    NAME_MAX_LEN = 100

    order = ForeignKey(to=Order, on_delete=PROTECT)
    promo = ForeignKey(to=PromoCode, on_delete=PROTECT)
    applied_amount = DecimalField(max_digits=10, decimal_places=2)