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

class Restaurant(Model):
    """
    Restaurant database(table) model
    """
    NAME_MAX_LEN = 100

    name = CharField(max_length=NAME_MAX_LEN)
    description = TextField
    created_at = DateTimeField


class Category(Model):
    """
    Category database(table) model
    """ 
    NAME_MAX_LEN = 100

    name = CharField(max_length=NAME_MAX_LEN)
    

class MenuItem(Model):
    """
    Menu item database(table) model
    """ 

    NAME_MAX_LEN = 100

    restaurant = ForeignKey(
        to=Restaurant, on_delete=PROTECT
    )
    name = CharField(max_length=NAME_MAX_LEN)
    description = TextField
    base_price = DecimalField(
        max_digits=10, decimal_places=2   
    )
    is_available = BooleanField(default=True)

class ItemCategory(Model):
    """
    MenuItemCategory item database(table) model
    """ 

    item = ForeignKey(
        to=MenuItem, on_delete=PROTECT
    )
    caseategory = ForeignKey(
        to=Category, on_delete=PROTECT
    )
    position = IntegerField

class Option(Model):
    """
    Option database(table) model
    """ 

    NAME_MAX_LEN = 100

    name = CharField(max_length=NAME_MAX_LEN)
    description = TextField
    
class ItemOption(Model):
    """
    MenuItemOption database(table) model
    """ 

    item = ForeignKey(
        to=MenuItem, on_delete=PROTECT
    )
    option = ForeignKey(
        to=Option, on_delete=PROTECT
    )
    price_delta = DecimalField(
        max_digits=10, decimal_places=2
    )
    is_default = BooleanField(default=True)