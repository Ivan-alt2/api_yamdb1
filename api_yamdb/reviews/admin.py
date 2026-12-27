from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from reviews.models import (
    Category,
    Comment,
    Genre,
    Review,
    Title,
    User,
)

EMPTY_VALUE = '-пусто-'
MAX_DISPLAY_LENGTH = 30


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = (
        'username',
        'email',
        'first_name',
        'last_name',
        'bio_info',
        'role',
        'is_superuser',
    )
    list_editable = ('role',)
    search_fields = ('username', 'email', 'first_name', 'last_name')
    list_filter = ('role',)

    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Персональные данные', {
            'fields': (
                'first_name',
                'last_name',
                'email',
                'bio',
                'role',
            ),
        }),
        ('Разрешения', {
            'fields': (
                'is_active',
                'is_staff',
                'is_superuser',
                'groups',
                'user_permissions',
            ),
        }),
        ('Прочее', {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (
            None,
            {
                'classes': ('wide',),
                'fields': ('username', 'password1', 'password2'),
            },
        ),
    )

    @admin.display(description='Инфо')
    def bio_info(self, user):
        return user.bio[:MAX_DISPLAY_LENGTH]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name',)
    list_filter = ('slug',)
    empty_value_display = EMPTY_VALUE


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name',)
    list_filter = ('slug',)
    empty_value_display = EMPTY_VALUE


class ReviewInline(admin.TabularInline):
    model = Review
    extra = 0


@admin.register(Title)
class TitleAdmin(admin.ModelAdmin):
    list_display = ('name', 'year', 'category', 'description_info')
    search_fields = ('name',)
    list_filter = ('category',)
    empty_value_display = EMPTY_VALUE
    inlines = (ReviewInline,)

    @admin.display(description='Описание')
    def description_info(self, title):
        return title.description[:MAX_DISPLAY_LENGTH]


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'text_info', 'score', 'pub_date')
    search_fields = ('text',)
    list_filter = ('score', 'pub_date')
    empty_value_display = EMPTY_VALUE

    @admin.display(description='Отзыв')
    def text_info(self, review):
        return review.text[:MAX_DISPLAY_LENGTH]


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('review', 'author', 'text_info', 'pub_date')
    search_fields = ('text',)
    list_filter = ('pub_date',)
    empty_value_display = EMPTY_VALUE

    @admin.display(description='Комментарий')
    def text_info(self, comment):
        return comment.text[:MAX_DISPLAY_LENGTH]
