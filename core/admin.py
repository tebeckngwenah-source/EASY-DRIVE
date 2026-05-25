from django.contrib import admin
from django.utils.html import format_html
from .models import ContactMessage, Service, Testimonial


# ============================================================
# CONTACT MESSAGE ADMIN
# ============================================================
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):

    # ✅ FIX: Added 'is_read' actual field to list_display
    list_display = [
        'colored_name',
        'email_link',
        'phone_whatsapp',
        'service_badge',
        'country_flag',
        'created_at_formatted',
        'read_status',
        'is_read',          # ← actual field needed for list_editable
    ]

    list_filter = [
        'is_read',
        'country',
        'service',
        ('created_at', admin.DateFieldListFilter),
    ]

    search_fields = [
        'name',
        'email',
        'phone',
        'message',
        'country',
        'service',
    ]

    # ✅ FIX: 'is_read' is now in list_display so this works
    list_editable = ['is_read']

    readonly_fields = [
        'created_at',
        'whatsapp_button',
        'email_button',
        'message_preview',
    ]

    ordering = ['-created_at']
    list_per_page = 20
    date_hierarchy = 'created_at'

    fieldsets = (
        (
            '👤 Client Information',
            {
                'fields': (
                    'name',
                    'email',
                    'phone',
                    'country',
                ),
                'classes': ('wide',),
            }
        ),
        (
            '📋 Service Details',
            {
                'fields': (
                    'service',
                    'message',
                    'message_preview',
                ),
                'classes': ('wide',),
            }
        ),
        (
            '⚡ Quick Actions',
            {
                'fields': (
                    'whatsapp_button',
                    'email_button',
                ),
                'classes': ('wide',),
            }
        ),
        (
            '✅ Status & Date',
            {
                'fields': (
                    'is_read',
                    'created_at',
                ),
                'classes': ('wide',),
            }
        ),
    )

    # -------------------------------------------------------
    # CUSTOM DISPLAY METHODS
    # -------------------------------------------------------

    def colored_name(self, obj):
        color = '#0d3b8e' if obj.is_read else '#dc3545'
        icon = '✅' if obj.is_read else '🔴'
        return format_html(
            '<span style="color:{}; font-weight:700;">{} {}</span>',
            color, icon, obj.name
        )
    colored_name.short_description = 'Client Name'
    colored_name.admin_order_field = 'name'

    def email_link(self, obj):
        return format_html(
            '<a href="mailto:{}" style="color:#1a56c4; font-weight:500;">'
            '📧 {}</a>',
            obj.email, obj.email
        )
    email_link.short_description = 'Email'
    email_link.admin_order_field = 'email'

    def phone_whatsapp(self, obj):
        if obj.phone:
            clean_phone = obj.phone.replace(
                ' ', '').replace('-', '').replace(
                '+', '').replace('(', '').replace(')', '')
            return format_html(
                '<a href="https://wa.me/{}" target="_blank" '
                'style="background:linear-gradient(135deg,#25d366,#128c7e);'
                'color:#fff; padding:4px 12px; border-radius:20px;'
                'text-decoration:none; font-size:0.78rem; font-weight:600;">'
                '💬 {}</a>',
                clean_phone, obj.phone
            )
        return format_html(
            '<span style="color:#ccc; font-size:0.8rem;">Not provided</span>'
        )
    phone_whatsapp.short_description = 'Phone / WhatsApp'

    def service_badge(self, obj):
        if obj.service:
            return format_html(
                '<span style="background:#e8f0fe; color:#1a56c4;'
                'padding:4px 10px; border-radius:20px;'
                'font-size:0.75rem; font-weight:600;">📄 {}</span>',
                obj.service
            )
        return format_html(
            '<span style="color:#ccc; font-size:0.8rem;">Not specified</span>'
        )
    service_badge.short_description = 'Service'
    service_badge.admin_order_field = 'service'

    def country_flag(self, obj):
        flags = {
            'Spain': '🇪🇸',
            'Germany': '🇩🇪',
            'France': '🇫🇷',
            'Italy': '🇮🇹',
            'Netherlands': '🇳🇱',
            'Belgium': '🇧🇪',
            'Portugal': '🇵🇹',
            'Sweden': '🇸🇪',
            'Norway': '🇳🇴',
            'Poland': '🇵🇱',
            'Switzerland': '🇨🇭',
            'United Kingdom': '🇬🇧',
            'United States': '🇺🇸',
            'Other': '🌍',
        }
        flag = flags.get(obj.country, '🌍')
        country = obj.country or 'Unknown'
        return format_html(
            '<span style="font-size:0.88rem;">{} {}</span>',
            flag, country
        )
    country_flag.short_description = 'Country'
    country_flag.admin_order_field = 'country'

    def created_at_formatted(self, obj):
        return format_html(
            '<span style="color:#6c757d; font-size:0.82rem;">📅 {}</span>',
            obj.created_at.strftime('%b %d, %Y %I:%M %p')
        )
    created_at_formatted.short_description = 'Received'
    created_at_formatted.admin_order_field = 'created_at'

    def read_status(self, obj):
        if obj.is_read:
            return format_html(
                '<span style="background:#d4edda; color:#155724;'
                'padding:4px 12px; border-radius:20px;'
                'font-size:0.75rem; font-weight:700;">✅ Read</span>'
            )
        return format_html(
            '<span style="background:#f8d7da; color:#721c24;'
            'padding:4px 12px; border-radius:20px;'
            'font-size:0.75rem; font-weight:700;">🔴 Unread</span>'
        )
    read_status.short_description = 'Status Badge'
    read_status.admin_order_field = 'is_read'

    def whatsapp_button(self, obj):
        if obj.phone:
            clean = obj.phone.replace(
                ' ', '').replace('-', '').replace(
                '+', '').replace('(', '').replace(')', '')
            return format_html(
                '<a href="https://wa.me/{}" target="_blank" '
                'style="display:inline-flex; align-items:center; gap:8px;'
                'background:linear-gradient(135deg,#25d366,#128c7e);'
                'color:#fff; padding:10px 25px; border-radius:50px;'
                'text-decoration:none; font-weight:700; font-size:0.9rem;'
                'box-shadow:0 4px 15px rgba(37,211,102,0.4);">'
                '💬 Reply on WhatsApp: {}</a>',
                clean, obj.phone
            )
        return format_html(
            '<span style="color:#ccc;">No phone number provided</span>'
        )
    whatsapp_button.short_description = 'WhatsApp Quick Reply'

    def email_button(self, obj):
        subject = (
            f"Re: Your Easy_Drive Inquiry — "
            f"{obj.service or 'Document Services'}"
        )
        body = (
            f"Dear {obj.name},%0D%0A%0D%0A"
            f"Thank you for contacting Easy_Drive!%0D%0A%0D%0A"
            f"We have reviewed your inquiry regarding: "
            f"{obj.service or 'document services'}.%0D%0A%0D%0A"
            f"Best regards,%0D%0AEasy_Drive Team%0D%0A"
            f"WhatsApp: +1 (614) 896-4289"
        )
        return format_html(
            '<a href="mailto:{}?subject={}&body={}" '
            'style="display:inline-flex; align-items:center; gap:8px;'
            'background:linear-gradient(135deg,#0d3b8e,#1a56c4);'
            'color:#fff; padding:10px 25px; border-radius:50px;'
            'text-decoration:none; font-weight:700; font-size:0.9rem;'
            'box-shadow:0 4px 15px rgba(13,59,142,0.4);">'
            '📧 Reply via Email: {}</a>',
            obj.email, subject, body, obj.email
        )
    email_button.short_description = 'Email Quick Reply'

    def message_preview(self, obj):
        return format_html(
            '<div style="background:#f8faff; border:1px solid #e0e7ff;'
            'border-left:4px solid #1a56c4; border-radius:8px;'
            'padding:15px 20px; font-size:0.9rem; color:#444;'
            'line-height:1.8; font-style:italic;">{}</div>',
            obj.message
        )
    message_preview.short_description = 'Message Preview'

    def changelist_view(self, request, extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = '📩 Contact Messages'
        total = ContactMessage.objects.count()
        unread = ContactMessage.objects.filter(is_read=False).count()
        read = ContactMessage.objects.filter(is_read=True).count()
        extra_context['total_messages'] = total
        extra_context['unread_messages'] = unread
        extra_context['read_messages'] = read
        return super().changelist_view(request, extra_context=extra_context)


# ============================================================
# SERVICE ADMIN
# ============================================================
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):

    # ✅ FIX: Added actual fields 'is_featured' and 'order'
    # alongside the custom method names
    list_display = [
        'service_title',
        'region_badge',
        'featured_status',
        'order_display',
        'is_featured',      # ← actual field needed for list_editable
        'order',            # ← actual field needed for list_editable
    ]

    list_filter = [
        'region',
        'is_featured',
    ]

    # ✅ FIX: Both fields now exist in list_display
    list_editable = [
        'is_featured',
        'order',
    ]

    search_fields = [
        'title',
        'description',
    ]

    ordering = ['order', 'title']
    list_per_page = 20

    fieldsets = (
        (
            '📋 Service Information',
            {
                'fields': ('title', 'description', 'icon'),
                'classes': ('wide',),
            }
        ),
        (
            '🌍 Region & Display',
            {
                'fields': ('region', 'is_featured', 'order'),
                'classes': ('wide',),
            }
        ),
    )

    def service_title(self, obj):
        icon = obj.icon or 'fas fa-file-alt'
        return format_html(
            '<span style="font-weight:700; color:#0d3b8e;">'
            '📋 {}</span>',
            obj.title
        )
    service_title.short_description = 'Service Title'
    service_title.admin_order_field = 'title'

    def region_badge(self, obj):
        colors = {
            'europe': ('#e8f0fe', '#1a56c4', '🇪🇺'),
            'uk': ('#fde8e8', '#c82333', '🇬🇧'),
            'usa': ('#e8fde8', '#155724', '🇺🇸'),
            'general': ('#f0f4ff', '#0d3b8e', '🌍'),
        }
        bg, color, flag = colors.get(
            obj.region, ('#f0f4ff', '#0d3b8e', '🌍')
        )
        return format_html(
            '<span style="background:{}; color:{}; padding:4px 12px;'
            'border-radius:20px; font-size:0.78rem; font-weight:700;">'
            '{} {}</span>',
            bg, color, flag, obj.get_region_display()
        )
    region_badge.short_description = 'Region'
    region_badge.admin_order_field = 'region'

    def featured_status(self, obj):
        if obj.is_featured:
            return format_html(
                '<span style="background:#fff3cd; color:#856404;'
                'padding:4px 12px; border-radius:20px;'
                'font-size:0.78rem; font-weight:700;">⭐ Featured</span>'
            )
        return format_html(
            '<span style="background:#f0f4ff; color:#6c757d;'
            'padding:4px 12px; border-radius:20px;'
            'font-size:0.78rem; font-weight:600;">— Standard</span>'
        )
    featured_status.short_description = 'Display Badge'
    featured_status.admin_order_field = 'is_featured'

    def order_display(self, obj):
        return format_html(
            '<span style="background:#e8f0fe; color:#1a56c4;'
            'padding:4px 12px; border-radius:20px;'
            'font-size:0.82rem; font-weight:700;">#{}</span>',
            obj.order
        )
    order_display.short_description = 'Order Badge'
    order_display.admin_order_field = 'order'


# ============================================================
# TESTIMONIAL ADMIN
# ============================================================
@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):

    # ✅ FIX: Added actual field 'is_active' to list_display
    list_display = [
        'client_name',
        'country_display',
        'star_rating',
        'message_snippet',
        'active_status',
        'created_at_display',
        'is_active',        # ← actual field needed for list_editable
    ]

    list_filter = [
        'is_active',
        'rating',
        'country',
    ]

    # ✅ FIX: 'is_active' is now in list_display so this works
    list_editable = ['is_active']

    search_fields = [
        'name',
        'country',
        'message',
    ]

    ordering = ['-created_at']
    list_per_page = 20
    readonly_fields = ['created_at', 'star_rating_display']

    fieldsets = (
        (
            '👤 Client Information',
            {
                'fields': ('name', 'country'),
                'classes': ('wide',),
            }
        ),
        (
            '💬 Testimonial',
            {
                'fields': ('message', 'rating', 'star_rating_display'),
                'classes': ('wide',),
            }
        ),
        (
            '⚙️ Settings',
            {
                'fields': ('is_active', 'created_at'),
                'classes': ('wide',),
            }
        ),
    )

    def client_name(self, obj):
        initials = ''.join(
            [n[0].upper() for n in obj.name.split()[:2]]
        )
        return format_html(
            '<div style="display:flex; align-items:center; gap:10px;">'
            '<div style="width:38px; height:38px; background:linear-gradient'
            '(135deg,#0d3b8e,#1a56c4); border-radius:50%; display:flex;'
            'align-items:center; justify-content:center; color:#fff;'
            'font-weight:700; font-size:0.8rem; flex-shrink:0;">{}</div>'
            '<span style="font-weight:700; color:#0d3b8e;">{}</span>'
            '</div>',
            initials, obj.name
        )
    client_name.short_description = 'Client'
    client_name.admin_order_field = 'name'

    def country_display(self, obj):
        flags = {
            'Spain': '🇪🇸', 'Germany': '🇩🇪', 'France': '🇫🇷',
            'Italy': '🇮🇹', 'Netherlands': '🇳🇱', 'Belgium': '🇧🇪',
            'Portugal': '🇵🇹', 'Sweden': '🇸🇪', 'Norway': '🇳🇴',
            'Poland': '🇵🇱', 'Switzerland': '🇨🇭',
            'United Kingdom': '🇬🇧', 'United States': '🇺🇸',
        }
        flag = flags.get(obj.country, '🌍')
        return format_html(
            '<span style="font-size:0.88rem;">{} {}</span>',
            flag, obj.country
        )
    country_display.short_description = 'Country'
    country_display.admin_order_field = 'country'

    def star_rating(self, obj):
        stars = '⭐' * obj.rating + '☆' * (5 - obj.rating)
        return format_html(
            '<span style="font-size:1rem; letter-spacing:2px;" '
            'title="{}/5 stars">{}</span>',
            obj.rating, stars
        )
    star_rating.short_description = 'Rating'
    star_rating.admin_order_field = 'rating'

    def star_rating_display(self, obj):
        stars = '⭐' * obj.rating + '☆' * (5 - obj.rating)
        return format_html(
            '<div style="font-size:1.5rem; letter-spacing:3px;">{}</div>'
            '<p style="color:#6c757d; font-size:0.85rem; margin-top:5px;">'
            '{} out of 5 stars</p>',
            stars, obj.rating
        )
    star_rating_display.short_description = 'Star Rating Preview'

    def message_snippet(self, obj):
        snippet = (
            obj.message[:80] + '...'
            if len(obj.message) > 80
            else obj.message
        )
        return format_html(
            '<span style="color:#6c757d; font-style:italic;'
            'font-size:0.85rem;">{}</span>',
            snippet
        )
    message_snippet.short_description = 'Message'

    def active_status(self, obj):
        if obj.is_active:
            return format_html(
                '<span style="background:#d4edda; color:#155724;'
                'padding:4px 12px; border-radius:20px;'
                'font-size:0.75rem; font-weight:700;">✅ Active</span>'
            )
        return format_html(
            '<span style="background:#f8d7da; color:#721c24;'
            'padding:4px 12px; border-radius:20px;'
            'font-size:0.75rem; font-weight:700;">❌ Hidden</span>'
        )
    active_status.short_description = 'Status Badge'
    active_status.admin_order_field = 'is_active'

    def created_at_display(self, obj):
        return format_html(
            '<span style="color:#6c757d; font-size:0.82rem;">📅 {}</span>',
            obj.created_at.strftime('%b %d, %Y')
        )
    created_at_display.short_description = 'Date Added'
    created_at_display.admin_order_field = 'created_at'