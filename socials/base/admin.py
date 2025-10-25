from django.contrib import admin
from .models import *

# Customize admin site header and title
admin.site.site_header = "SocialHub Administration"
admin.site.site_title = "SocialHub Admin"
admin.site.index_title = "Welcome to SocialHub Administration"

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'fname', 'lname', 'username', 'profileimg')
    list_filter = ('user__date_joined',)
    search_fields = ('user__username', 'fname', 'lname', 'username')
    readonly_fields = ('user',)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'post_date', 'no_of_likes', 'location')
    list_filter = ('post_date', 'author')
    search_fields = ('title', 'author__fname', 'author__lname')
    date_hierarchy = 'post_date'
    ordering = ('-post_date',)

@admin.register(FollowersCount)
class FollowersCountAdmin(admin.ModelAdmin):
    list_display = ('follower', 'user')
    list_filter = ('follower', 'user')
    search_fields = ('follower', 'user')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'post', 'date_added')
    list_filter = ('date_added', 'post')
    search_fields = ('name', 'body', 'post__title')
    date_hierarchy = 'date_added'

@admin.register(LikePost)
class LikePostAdmin(admin.ModelAdmin):
    list_display = ('username', 'post_id')
    list_filter = ('username',)
    search_fields = ('username', 'post_id')



