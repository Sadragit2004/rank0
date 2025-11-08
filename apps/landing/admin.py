from django.contrib import admin
from django.utils.html import format_html
from .models import (
    LandingPage, DynamicBox, FAQItem, Review, TextImageBlock, Button,
    HorizontalBox, Plan, Feature, Menu, MenuItem, Footer, FooterColumn, FooterLink,
    ContactInfo, PhoneNumber, Email, PortfolioItem, SocialMedia,
    GalleryItem, TeamMember, PartnerBrand, Banner, Slider, Slide
)

# ================================
# Inline Classes (کلاس‌های inline)
# ================================

class DynamicBoxInline(admin.TabularInline):
    model = DynamicBox
    extra = 1
    fields = ('text', 'image', 'svg_code', 'background_color', 'order')

class FAQItemInline(admin.TabularInline):
    model = FAQItem
    extra = 1
    fields = ('question', 'answer', 'order')

class ReviewInline(admin.TabularInline):
    model = Review
    extra = 1
    fields = ('rating', 'text', 'profile_picture', 'email', 'is_approved')

class TextImageBlockInline(admin.TabularInline):
    model = TextImageBlock
    extra = 1
    fields = ('title', 'text', 'image', 'image_position', 'order')

class ButtonInline(admin.TabularInline):
    model = Button
    extra = 1
    fields = ('title', 'link', 'follow_type', 'order')

class HorizontalBoxInline(admin.TabularInline):
    model = HorizontalBox
    extra = 1
    fields = ('title', 'description', 'background_image', 'button_title', 'button_link', 'button_follow_type', 'order')

class PlanInline(admin.TabularInline):
    model = Plan
    extra = 1
    fields = ('name', 'price', 'description', 'order')

class SocialMediaInline(admin.TabularInline):
    model = SocialMedia
    extra = 1
    fields = ('name', 'link', 'icon', 'order')

class GalleryItemInline(admin.TabularInline):
    model = GalleryItem
    extra = 1
    fields = ('title', 'description', 'image', 'order')

class TeamMemberInline(admin.TabularInline):
    model = TeamMember
    extra = 1
    fields = ('name', 'role', 'bio', 'photo', 'linkedin', 'twitter', 'instagram', 'order')

class PartnerBrandInline(admin.TabularInline):
    model = PartnerBrand
    extra = 1
    fields = ('name', 'logo', 'link', 'order')

class BannerInline(admin.TabularInline):
    model = Banner
    extra = 1
    fields = ('title', 'text', 'image', 'link', 'position', 'is_active', 'order')

class SliderInline(admin.TabularInline):
    model = Slider
    extra = 1
    fields = ('title', 'position', 'is_active')

class SlideInline(admin.TabularInline):
    model = Slide
    extra = 1
    fields = ('image', 'title', 'description', 'button_text', 'button_link', 'order', 'is_active')

class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 1
    fields = ('title', 'link', 'parent', 'order')
    fk_name = 'menu'

class FooterColumnInline(admin.TabularInline):
    model = FooterColumn
    extra = 1
    fields = ('title', 'order')

class FooterLinkInline(admin.TabularInline):
    model = FooterLink
    extra = 1
    fields = ('title', 'link', 'order')
    fk_name = 'column'

class PhoneNumberInline(admin.TabularInline):
    model = PhoneNumber
    extra = 1
    fields = ('number', 'is_landline')

class EmailInline(admin.TabularInline):
    model = Email
    extra = 1
    fields = ('email_address',)

class PortfolioItemInline(admin.TabularInline):
    model = PortfolioItem.pages.through
    extra = 1
    verbose_name = "نمونه کار"
    verbose_name_plural = "نمونه کارها"

class FeatureInline(admin.TabularInline):
    model = Feature.plans.through
    extra = 1
    verbose_name = "ویژگی"
    verbose_name_plural = "ویژگی‌ها"

# ================================
# Admin Classes (کلاس‌های ادمین)
# ================================

@admin.register(LandingPage)
class LandingPageAdmin(admin.ModelAdmin):
    list_display = ("title", "slug", "color_theme", "is_active", "created_at")
    list_filter = ("is_active", "created_at", "updated_at")
    search_fields = ("title", "slug", "meta_title", "meta_description")
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ("created_at", "updated_at")

    fieldsets = (
        ("اطلاعات اصلی", {
            "fields": ("types","title", "slug", "description",'banner',"video", "color_theme", "is_active",'mobileNumber','logoorg',)
        }),
        ("تنظیمات سئو", {
            "fields": ("meta_title","og_image","alt","meta_description", "site_name", "meta_canonical", "meta_robots"),
            "classes": ("collapse",)
        }),
        ("سوالات متداول", {
            "fields": ("faq_general_description",),
            "classes": ("collapse",)
        }),
        ("تاریخ‌ها", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",)
        })
    )

    inlines = [
        DynamicBoxInline,
        FAQItemInline,
        ReviewInline,
        TextImageBlockInline,
        ButtonInline,
        HorizontalBoxInline,
        PlanInline,
        SocialMediaInline,
        GalleryItemInline,
        TeamMemberInline,
        PartnerBrandInline,
        BannerInline,
        SliderInline,
    ]



from .models import Music

@admin.register(Music)
class MusicAdmin(admin.ModelAdmin):
    list_display = ('title', 'artist', 'page', 'audio_player', 'duration', 'order', 'is_active', 'created_at',)
    list_filter = ('page', 'is_active', 'created_at')
    search_fields = ('title', 'artist', 'page__title')
    list_editable = ('order', 'is_active')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        (None, {
            'fields': ('page', 'title','image','artist', 'audio_file', 'duration', 'order', 'is_active')
        }),
        ('تاریخ‌ها', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def audio_player(self, obj):
        if obj.audio_file:
            return format_html(
                '<audio controls style="height: 30px; width: 200px;">'
                '<source src="{}" type="audio/mpeg">'
                'مرورگر شما از پخش کننده صوتی پشتیبانی نمی‌کند.'
                '</audio>',
                obj.audio_file.url
            )
        return "فایلی وجود ندارد"
    audio_player.short_description = 'پخش کننده'

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('page')


@admin.register(DynamicBox)
class DynamicBoxAdmin(admin.ModelAdmin):
    list_display = ("page", "text_preview", "has_image", "has_svg", "order")
    list_filter = ("page", "created_at")
    search_fields = ("text", "page__title")

    def text_preview(self, obj):
        return obj.text[:50] + "..." if len(obj.text) > 50 else obj.text
    text_preview.short_description = "متن"

    def has_image(self, obj):
        return bool(obj.image)
    has_image.boolean = True
    has_image.short_description = "تصویر دارد"

    def has_svg(self, obj):
        return bool(obj.svg_code)
    has_svg.boolean = True
    has_svg.short_description = "SVG دارد"

@admin.register(FAQItem)
class FAQItemAdmin(admin.ModelAdmin):
    list_display = ("question", "page", "order")
    list_filter = ("page",)
    search_fields = ("question", "answer", "page__title")

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("page", "rating", "email", "is_approved", "created_at")
    list_filter = ("page", "rating", "is_approved", "created_at")
    search_fields = ("text", "email", "page__title")
    list_editable = ("is_approved",)

@admin.register(TextImageBlock)
class TextImageBlockAdmin(admin.ModelAdmin):
    list_display = ("title", "page", "image_position", "order")
    list_filter = ("page", "image_position")
    search_fields = ("title", "text", "page__title")

@admin.register(Button)
class ButtonAdmin(admin.ModelAdmin):
    list_display = ("title", "page", "link", "follow_type", "order")
    list_filter = ("page", "follow_type")
    search_fields = ("title", "link", "page__title")

@admin.register(HorizontalBox)
class HorizontalBoxAdmin(admin.ModelAdmin):
    list_display = ("title", "page", "has_background_image", "order")
    list_filter = ("page",)
    search_fields = ("title", "description", "page__title")

    def has_background_image(self, obj):
        return bool(obj.background_image)
    has_background_image.boolean = True
    has_background_image.short_description = "پس‌زمینه دارد"

@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ("name", "page", "price", "order")
    list_filter = ("page",)
    search_fields = ("name", "description", "page__title")
    inlines = [FeatureInline]

@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ("key", "value", "is_checked")
    list_filter = ("is_checked",)
    search_fields = ("key", "value")
    filter_horizontal = ("plans",)

@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ("page", "name")
    list_filter = ("page",)
    search_fields = ("name", "page__title")
    inlines = [MenuItemInline]

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("title", "menu", "parent", "link", "order")
    list_filter = ("menu", "parent")
    search_fields = ("title", "link", "menu__name")
    raw_id_fields = ("parent",)

@admin.register(Footer)
class FooterAdmin(admin.ModelAdmin):
    list_display = ("page", "has_logo", "logo_text")
    list_filter = ("page",)
    search_fields = ("logo_text", "copyright_text", "page__title")
    inlines = [FooterColumnInline]

    def has_logo(self, obj):
        return bool(obj.logo)
    has_logo.boolean = True
    has_logo.short_description = "لوگو دارد"

@admin.register(FooterColumn)
class FooterColumnAdmin(admin.ModelAdmin):
    list_display = ("title", "footer", "order")
    list_filter = ("footer",)
    search_fields = ("title", "footer__page__title")
    inlines = [FooterLinkInline]

@admin.register(FooterLink)
class FooterLinkAdmin(admin.ModelAdmin):
    list_display = ("title", "column", "link", "order")
    list_filter = ("column",)
    search_fields = ("title", "link", "column__title")

@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ("page", "address_preview")
    list_filter = ("page",)
    search_fields = ("address", "page__title")
    inlines = [PhoneNumberInline, EmailInline]

    def address_preview(self, obj):
        return obj.address[:50] + "..." if len(obj.address) > 50 else obj.address
    address_preview.short_description = "آدرس"

@admin.register(PhoneNumber)
class PhoneNumberAdmin(admin.ModelAdmin):
    list_display = ("number", "contact_info", "is_landline")
    list_filter = ("is_landline", "contact_info__page")
    search_fields = ("number", "contact_info__page__title")

@admin.register(Email)
class EmailAdmin(admin.ModelAdmin):
    list_display = ("email_address", "contact_info")
    list_filter = ("contact_info__page",)
    search_fields = ("email_address", "contact_info__page__title")

@admin.register(PortfolioItem)
class PortfolioItemAdmin(admin.ModelAdmin):
    list_display = ("title", "work_type", "has_link")
    list_filter = ("work_type",)
    search_fields = ("title", "description")
    filter_horizontal = ("pages",)

    def has_link(self, obj):
        return bool(obj.link)
    has_link.boolean = True
    has_link.short_description = "لینک دارد"

@admin.register(SocialMedia)
class SocialMediaAdmin(admin.ModelAdmin):
    list_display = ("name", "page", "link", "order")
    list_filter = ("page",)
    search_fields = ("name", "link", "page__title")

@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ("title", "page", "order")
    list_filter = ("page",)
    search_fields = ("title", "description", "page__title")

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "page", "order")
    list_filter = ("page",)
    search_fields = ("name", "role", "bio", "page__title")

@admin.register(PartnerBrand)
class PartnerBrandAdmin(admin.ModelAdmin):
    list_display = ("name", "page", "has_link", "order")
    list_filter = ("page",)
    search_fields = ("name", "page__title")

    def has_link(self, obj):
        return bool(obj.link)
    has_link.boolean = True
    has_link.short_description = "لینک دارد"

@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ("title", "page", "position", "is_active", "order")
    list_filter = ("page", "position", "is_active")
    search_fields = ("title", "text", "page__title")
    list_editable = ("is_active", "order")

@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ("title", "page", "position", "is_active")
    list_filter = ("page", "position", "is_active")
    search_fields = ("title", "page__title")
    inlines = [SlideInline]

@admin.register(Slide)
class SlideAdmin(admin.ModelAdmin):
    list_display = ("slider", "title_preview", "has_image", "is_active", "order")
    list_filter = ("slider", "is_active")
    search_fields = ("title", "description", "slider__title")
    list_editable = ("is_active", "order")

    def title_preview(self, obj):
        return obj.title[:30] + "..." if obj.title and len(obj.title) > 30 else obj.title
    title_preview.short_description = "عنوان"

    def has_image(self, obj):
        return bool(obj.image)
    has_image.boolean = True
    has_image.short_description = "تصویر دارد"

# ================================
# تنظیمات ادمین سایت
# ================================

admin.site.site_header = "مدیریت صفحات لندینگ"
admin.site.site_title = "پنل مدیریت لندینگ"
admin.site.index_title = "خوش آمدید به پنل مدیریت صفحات لندینگ"

from .models import Section

@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ("id", "landing", "section_type", "order", "get_section_name")
    list_filter = ("landing", "section_type")
    search_fields = ("landing__title",)
    ordering = ("landing", "order")
    list_editable = ("order",)

    def get_section_name(self, obj):
        return obj.get_section_type_display()
    get_section_name.short_description = "نوع سکشن"