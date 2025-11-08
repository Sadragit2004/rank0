from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from .models import LandingPage
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator

class LandingPageListView(ListView):
    """
    ویو برای نمایش لیست تمام لندینگ پیج‌ها
    """
    model = LandingPage
    template_name = 'landing_app/landing_list.html'
    context_object_name = 'landing_pages'

    def get_queryset(self):
        return LandingPage.objects.filter(is_active=True).order_by('-created_at')


    
class LandingPageDetailView(DetailView):
    """
    ویو برای نمایش جزئیات یک لندینگ پیج
    """
    model = LandingPage
    template_name = 'landing/land.html'
    context_object_name = 'landing'
    slug_url_kwarg = 'slug'

    @method_decorator(cache_page(0 * 0))
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        landing_page = self.object

        # اضافه کردن سکشن‌ها با ترتیب
        context['sections'] = landing_page.sections.all()

        # اضافه کردن تمام داده‌های مرتبط به context
        context.update({
            'dynamic_boxes': landing_page.dynamic_boxes.all(),
            'faq_items': landing_page.faq_items.all(),
            'reviews': landing_page.reviews.filter(is_approved=True),
            'text_image_blocks': landing_page.text_image_blocks.all(),
            'buttons': landing_page.buttons.all(),
            'horizontal_boxes': landing_page.horizontal_boxes.all(),
            'plans': landing_page.plans.all().prefetch_related('features'),
            'social_medias': landing_page.social_medias.all(),
            'gallery_items': landing_page.gallery_items.all(),
            'team_members': landing_page.team_members.all(),
            'partners': landing_page.partners.all(),
            'banners': landing_page.banners.filter(is_active=True),
            'sliders': landing_page.sliders.filter(is_active=True).prefetch_related('slides'),
            'portfolio_items': landing_page.portfolio_items.all(),
            # اضافه کردن موزیک‌های فعال
            'musics': landing_page.musics.filter(is_active=True).order_by('order'),
        })

        # اضافه کردن منو و فوتر اگر وجود دارند
        if hasattr(landing_page, 'menu'):
            context['menu'] = landing_page.menu
            context['menu_items'] = self.get_menu_items(landing_page.menu)

        if hasattr(landing_page, 'footer'):
            context['footer'] = landing_page.footer
            context['footer_columns'] = landing_page.footer.columns.all().prefetch_related('links')

        # اطلاعات تماس
        contact_info = landing_page.contact_info.first()
        if contact_info:
            context['contact_info'] = contact_info
            context['phone_numbers'] = contact_info.phone_numbers.all()
            context['emails'] = contact_info.emails.all()

        return context

    def get_menu_items(self, menu, parent=None):
        """دریافت آیتم‌های منو به صورت درختی"""
        items = menu.items.filter(parent=parent).order_by('order')
        menu_items = []

        for item in items:
            menu_items.append({
                'item': item,
                'children': self.get_menu_items(menu, item)
            })

        return menu_items