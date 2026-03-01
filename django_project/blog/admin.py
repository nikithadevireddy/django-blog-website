from django.contrib import admin
from .models import Post, Category, Comment, UserActivity


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Admin interface for Category model"""
    list_display = ['name', 'slug', 'created_at']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']
    ordering = ['name']


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Admin interface for Post model"""
    list_display = ['title', 'author', 'category', 'date_posted', 'likes_count', 'views_count', 'is_published']
    list_filter = ['date_posted', 'category', 'is_published']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}
    ordering = ['-date_posted']
    date_hierarchy = 'date_posted'
    
    # Fields to show when editing
    fieldsets = (
        ('Post Information', {
            'fields': ('title', 'slug', 'content', 'category')
        }),
        ('Author & Status', {
            'fields': ('author', 'is_published')
        }),
        ('Statistics', {
            'fields': ('likes_count', 'views_count'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('date_posted',),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ['likes_count', 'views_count', 'date_posted']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """Admin interface for Comment model"""
    list_display = ['post', 'author', 'content_preview', 'is_approved', 'created_at']
    list_filter = ['is_approved', 'created_at']
    search_fields = ['content', 'author__username', 'post__title']
    ordering = ['-created_at']
    date_hierarchy = 'created_at'
    
    actions = ['approve_comments', 'disapprove_comments']
    
    def content_preview(self, obj):
        """Show a preview of the comment content"""
        return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content
    content_preview.short_description = 'Content'
    
    def approve_comments(self, request, queryset):
        """Mark selected comments as approved"""
        queryset.update(is_approved=True)
        self.message_user(request, 'Selected comments have been approved.')
    approve_comments.short_description = 'Approve selected comments'
    
    def disapprove_comments(self, request, queryset):
        """Mark selected comments as not approved"""
        queryset.update(is_approved=False)
        self.message_user(request, 'Selected comments have been disapproved.')
    disapprove_comments.short_description = 'Disapprove selected comments'


@admin.register(UserActivity)
class UserActivityAdmin(admin.ModelAdmin):
    """Admin interface for UserActivity model"""
    list_display = ['user', 'post', 'action', 'timestamp', 'ip_address']
    list_filter = ['action', 'timestamp']
    search_fields = ['user__username', 'post__title']
    ordering = ['-timestamp']
    date_hierarchy = 'timestamp'
    
    # Make it read-only since we track activities
    readonly_fields = ['user', 'post', 'action', 'timestamp', 'ip_address', 'user_agent']
