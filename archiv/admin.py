from django.contrib import admin

from archiv.models import Book, Person, Place

admin.site.register(Person)
admin.site.register(Place)
admin.site.register(Book)
