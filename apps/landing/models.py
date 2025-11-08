from django.db import models
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from ckeditor_uploader.fields import RichTextUploadingField
from funcs import FileUpload
from django.db import models
from django.utils.translation import gettext_lazy as _

# ==============================================================================
# Helper Functions & Classes (توابع و کلاس‌های کمکی)
# ==============================================================================

# فرض می‌شود این توابع و کلاس‌ها در فایل funcs.py یا helpers.py پروژه شما وجود دارند.
# این بخش برای کامل بودن کد و جلوگیری از خطا در اینجا شبیه‌سازی شده است.

def validate_image_or_svg(value):
    """یک ولیدیتور نمونه برای بررسی فرمت فایل."""
    ext = value.name.split('.')[-1].lower()
    if ext not in ['jpg', 'jpeg', 'png', 'gif', 'svg']:
        raise ValidationError(_('فرمت فایل پشتیبانی نمی‌شود. فقط jpg, jpeg, png, gif, svg مجاز هستند.'))




# ==============================================================================
# Abstract Base Models (مدل‌های پایه انتزاعی)
# ==============================================================================

class BaseModel(models.Model):
    """
    یک مدل پایه انتزاعی که فیلدهای مشترک را برای سایر مدل‌ها فراهم می‌کند.
    """
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('تاریخ ایجاد'))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_('تاریخ بروزرسانی'))

    class Meta:
        abstract = True
        ordering = ['-created_at']


# ==============================================================================
# Landing Page Core Model (مدل اصلی لندینگ پیج)
# ==============================================================================





class LandingPage(BaseModel):
    """
    مدل اصلی برای هر صفحه لندینگ که تمام اجزا به آن متصل می‌شوند.
    """
    # General Information
     # انواع لندینگ پیج
    LANDING_TYPES = [
        ('restaurant', _('منو رستوران')),
        ('corporate', _('سایت شرکتی')),
        ('music', _('سایت موزیک')),
        ('default', _('پیش فرض')),
    ]

    # General Information
    types = models.CharField(max_length=20, choices=LANDING_TYPES, default='default', verbose_name=_('نوع لندینگ پیج'))
    title = models.CharField(max_length=255, verbose_name=_('عنوان صفحه'))
    slug = models.SlugField(max_length=255, unique=True, verbose_name=_('اسلاگ (آدرس صفحه)'))
    description = RichTextUploadingField(verbose_name=_('توضیحات اصلی (ادیتور)'), config_name='special', blank=True, null=True)
    upload_file = FileUpload('landing_video','video')
    video = models.FileField(upload_to=upload_file.upload_to, verbose_name=_('فیلم'), blank=True, null=True)
    color_theme = models.CharField(max_length=7, default='#FFFFFF', verbose_name=_('کد رنگ تم'))
    is_active = models.BooleanField(default=True, verbose_name=_('آیا تیک خورده است؟'))
    mobileNumber = models.CharField(max_length=11,verbose_name='شماره موبایل',blank=True,null=True)
    upload_file = FileUpload('landing','logo')
    logoorg = models.FileField(upload_to=upload_file.upload_to, verbose_name=_('تصویر'), validators=[validate_image_or_svg], blank=True, null=True)
    upload_file = FileUpload('landing','banner')
    banner = models.FileField(upload_to=upload_file.upload_to, verbose_name=_('بنر سایت'), validators=[validate_image_or_svg], blank=True, null=True)



    meta_title = models.CharField(max_length=255, verbose_name=_('عنوان متا (برای سئو)'), blank=True)
    og_image = models.CharField(max_length=255, verbose_name=_('لینک تصویر متا  (برای سئو)'), blank=True)
    alt = models.CharField(max_length=255, verbose_name=_('متن جایگزین تصویر متا  (برای سئو)'), blank=True)
    meta_description = models.TextField(verbose_name=_('توضیحات متا (برای سئو)'), blank=True)
    site_name = models.CharField(max_length=300, verbose_name=_('  اسم سایت'), blank=True, help_text=_('کلمات را با کاما (,) جدا کنید'))
    meta_canonical = models.URLField(verbose_name=_('لینک کانونیکال'), blank=True, null=True)
    meta_robots = models.CharField(max_length=100, verbose_name=_('دستورات ربات‌های متا'), blank=True, help_text=_('مثال: index, follow یا noindex, nofollow'))

    # FAQ Section Header
    faq_general_description = RichTextUploadingField(verbose_name=_('توضیحات کلی بخش سوالات متداول'), blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('صفحه لندینگ')
        verbose_name_plural = _('صفحات لندینگ')


# ==============================================================================
# Page Component Models (مدل‌های اجزای صفحه)
# ==============================================================================

class DynamicBox(BaseModel):
    """
    باکس‌های داینامیک که شامل متن، عکس، SVG و رنگ پس‌زمینه هستند.
    """
    page = models.ForeignKey(LandingPage, on_delete=models.CASCADE, related_name='dynamic_boxes', verbose_name=_('صفحه مرجع'))
    text = models.TextField(verbose_name=_('متن'))
    upload_file = FileUpload('images','DynamicBox')
    image = models.FileField(upload_to=upload_file.upload_to, verbose_name=_('تصویر'), validators=[validate_image_or_svg], blank=True, null=True)
    svg_code = models.TextField(verbose_name=_('کد SVG'), blank=True, help_text=_('کد کامل SVG را اینجا وارد کنید'))
    background_color = models.CharField(max_length=7, default='#F1F1F1', verbose_name=_('رنگ پس‌زمینه'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('ترتیب نمایش'))

    def __str__(self):
        return f'باکس داینامیک برای {self.page.title}'

    class Meta:
        verbose_name = _('باکس داینامیک')
        verbose_name_plural = _('باکس‌های داینامیک')
        ordering = ['order']

class FAQItem(BaseModel):
    """
    آیتم‌های سوالات متداول، هر کدام شامل یک سوال و یک جواب.
    """
    page = models.ForeignKey(LandingPage, on_delete=models.CASCADE, related_name='faq_items', verbose_name=_('صفحه مرجع'))
    question = models.CharField(max_length=300, verbose_name=_('سوال'))
    answer = models.TextField(verbose_name=_('جواب'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('ترتیب نمایش'))

    def __str__(self):
        return self.question

    class Meta:
        verbose_name = _('سوال متداول')
        verbose_name_plural = _('سوالات متداول')
        ordering = ['order']

class Review(BaseModel):
    """
    مدل نظرات کاربران شامل ستاره، متن، عکس و ایمیل.
    """
    page = models.ForeignKey(LandingPage, on_delete=models.CASCADE, related_name='reviews', verbose_name=_('صفحه مرجع'))
    RATING_CHOICES = [(i, str(i)) for i in range(1, 6)]
    rating = models.PositiveSmallIntegerField(choices=RATING_CHOICES, verbose_name=_('تعداد ستاره'))
    text = models.TextField(verbose_name=_('متن نظر'))
    upload_file = FileUpload('images','Review')
    profile_picture = models.FileField(upload_to=upload_file.upload_to, verbose_name=_('عکس پروفایل'), blank=True, null=True, validators=[validate_image_or_svg])
    email = models.EmailField(verbose_name=_('ایمیل (نمایش داده نمی‌شود)'))
    is_approved = models.BooleanField(default=False, verbose_name=_('تایید شده'))

    def __str__(self):
        return f'نظر برای {self.page.title} با امتیاز {self.rating}'

    class Meta:
        verbose_name = _('نظر کاربر')
        verbose_name_plural = _('نظرات کاربران')


class TextImageBlock(BaseModel):
    """
    باکس‌های متن و تصویر (TM/MT) با قابلیت تعیین موقعیت چپ یا راست.
    """
    POSITION_CHOICES = [
        ('left', _('تصویر در چپ')),
        ('right', _('تصویر در راست')),
    ]
    page = models.ForeignKey(LandingPage, on_delete=models.CASCADE, related_name='text_image_blocks', verbose_name=_('صفحه مرجع'))
    title = models.CharField(max_length=255, verbose_name=_('عنوان'))
    text = RichTextUploadingField(verbose_name=_('متن'))
    upload_file = FileUpload('images','Review')
    image = models.FileField(upload_to=upload_file.upload_to, verbose_name=_('تصویر'), validators=[validate_image_or_svg])
    image_position = models.CharField(max_length=5, choices=POSITION_CHOICES, default='right', verbose_name=_('موقعیت تصویر'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('ترتیب نمایش'))

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('باکس متن و تصویر')
        verbose_name_plural = _('باکس‌های متن و تصویر')
        ordering = ['order']

class Button(BaseModel):
    """
    دکمه‌های قابل استفاده در بخش‌های مختلف صفحه.
    """
    FOLLOW_CHOICES = [
        ('follow', 'Follow'),
        ('nofollow', 'No Follow'),
    ]
    page = models.ForeignKey(LandingPage, on_delete=models.CASCADE, related_name='buttons', verbose_name=_('صفحه مرجع'))
    title = models.CharField(max_length=100, verbose_name=_('عنوان دکمه'))
    link = models.URLField(verbose_name=_('لینک'))
    follow_type = models.CharField(max_length=10, choices=FOLLOW_CHOICES, default='follow', verbose_name=_('نوع فالو'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('ترتیب نمایش'))

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('دکمه')
        verbose_name_plural = _('دکمه‌ها')
        ordering = ['order']

class HorizontalBox(BaseModel):
    """
    باکس افقی که شامل عنوان، توضیحات، دکمه و پس‌زمینه است.
    """
    page = models.ForeignKey(LandingPage, on_delete=models.CASCADE, related_name='horizontal_boxes', verbose_name=_('صفحه مرجع'))
    title = models.CharField(max_length=255, verbose_name=_('عنوان'))
    description = models.TextField(verbose_name=_('توضیحات'))
    upload_file = FileUpload('images','Review')
    background_image = models.FileField(upload_to=upload_file.upload_to, verbose_name=_('تصویر پس‌زمینه'), blank=True, null=True, validators=[validate_image_or_svg])
    button_title = models.CharField(max_length=100, verbose_name=_('عنوان دکمه'), blank=True)
    button_link = models.URLField(verbose_name=_('لینک دکمه'), blank=True)
    button_follow_type = models.CharField(max_length=10, choices=Button.FOLLOW_CHOICES, default='follow', verbose_name=_('نوع فالو دکمه'), blank=True)
    order = models.PositiveIntegerField(default=0, verbose_name=_('ترتیب نمایش'))

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('باکس افقی')
        verbose_name_plural = _('باکس‌های افقی')
        ordering = ['order']


# ==============================================================================
# Pricing Plan Models (مدل‌های پلن‌های قیمت‌گذاری)
# ==============================================================================

class Plan(BaseModel):
    """
    پلن‌های قیمت‌گذاری که به یک صفحه لندینگ متصل می‌شوند.
    """
    page = models.ForeignKey(LandingPage, on_delete=models.CASCADE, related_name='plans', verbose_name=_('صفحه مرجع'))
    name = models.CharField(max_length=100, verbose_name=_('نام پلن'))
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('قیمت'))
    description = models.TextField(blank=True, verbose_name=_('توضیحات پلن'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('ترتیب نمایش'))

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _('پلن قیمت')
        verbose_name_plural = _('پلن‌های قیمت')
        ordering = ['order']

class Feature(models.Model):
    """
    ویژگی‌های هر پلن قیمت‌گذاری.
    """
    plans = models.ManyToManyField(Plan, related_name='features', verbose_name=_('پلن‌ها'))
    key = models.CharField(max_length=200, verbose_name=_('نام ویژگی (کلید)'))
    value = models.CharField(max_length=200, verbose_name=_('مقدار ویژگی'), blank=True, help_text=_('مثال: 10GB یا فعال'))
    is_checked = models.BooleanField(default=True, verbose_name=_('آیا تیک خورده است؟'))

    def __str__(self):
        return self.key

    class Meta:
        verbose_name = _('ویژگی پلن')
        verbose_name_plural = _('ویژگی‌های پلن')


# ==============================================================================
# Navigation & Footer Models (مدل‌های منو و فوتر)
# ==============================================================================

class Menu(BaseModel):
    """
    مدل اصلی برای یک منو که به صفحه لندینگ تعلق دارد.
    """
    page = models.OneToOneField(LandingPage, on_delete=models.CASCADE, related_name='menu', verbose_name=_('صفحه مرجع'))
    name = models.CharField(max_length=100, verbose_name=_('نام منو'), default='منوی اصلی')

    def __str__(self):
        return f'منوی {self.page.title}'

    class Meta:
        verbose_name = _('منو')
        verbose_name_plural = _('منوها')

class MenuItem(models.Model):
    """
    آیتم‌های منو که می‌توانند زیرمجموعه یکدیگر باشند (دراپ‌دان).
    """
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE, related_name='items', verbose_name=_('منو'))
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children', verbose_name=_('آیتم والد'))
    title = models.CharField(max_length=100, verbose_name=_('عنوان'))
    link = models.CharField(max_length=255, verbose_name=_('لینک'), help_text=_('می‌تواند لینک داخلی (/about) یا خارجی (https://...) باشد'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('ترتیب نمایش'))

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('آیتم منو')
        verbose_name_plural = _('آیتم‌های منو')
        ordering = ['order']


class Footer(BaseModel):
    """
    مدل فوتر برای هر لندینگ پیج.
    """
    page = models.OneToOneField(LandingPage, on_delete=models.CASCADE, related_name='footer', verbose_name=_('صفحه مرجع'))
    upload_file = FileUpload('images','Footer')
    logo = models.FileField(upload_to=upload_file.upload_to, verbose_name=_('لوگو فوتر'), blank=True, null=True, validators=[validate_image_or_svg])
    logo_text = models.CharField(max_length=255, verbose_name=_('متن کنار لوگو'), blank=True)
    copyright_text = models.CharField(max_length=300, verbose_name=_('متن کپی‌رایت'), blank=True)

    def __str__(self):
        return f'فوتر صفحه {self.page.title}'

    class Meta:
        verbose_name = _('فوتر')
        verbose_name_plural = _('فوترها')

class FooterColumn(models.Model):
    """
    ستون‌های فوتر که هر کدام شامل یک عنوان و چندین لینک هستند.
    """
    footer = models.ForeignKey(Footer, on_delete=models.CASCADE, related_name='columns', verbose_name=_('فوتر'))
    title = models.CharField(max_length=100, verbose_name=_('عنوان ستون'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('ترتیب نمایش'))

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('ستون فوتر')
        verbose_name_plural = _('ستون‌های فوتر')
        ordering = ['order']

class FooterLink(models.Model):
    """
    لینک‌های داخل هر ستون فوتر.
    """
    column = models.ForeignKey(FooterColumn, on_delete=models.CASCADE, related_name='links', verbose_name=_('ستون'))
    title = models.CharField(max_length=100, verbose_name=_('عنوان لینک'))
    link = models.CharField(max_length=255, verbose_name=_('لینک'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('ترتیب نمایش'))

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('لینک فوتر')
        verbose_name_plural = _('لینک‌های فوتر')
        ordering = ['order']


# ==============================================================================
# Contact Info & Portfolio Models (مدل‌های اطلاعات تماس و نمونه کار)
# ==============================================================================


class ContactInfo(BaseModel):
    """
    یک مدل برای نگهداری اطلاعات تماس مختلف مربوط به یک صفحه.
    """
    page = models.ForeignKey(LandingPage, on_delete=models.CASCADE, related_name='contact_info', verbose_name=_('صفحه مرجع'))
    address = models.CharField(max_length=400, verbose_name=_('آدرس'), blank=True)
    name_co = models.CharField(max_length=100,verbose_name='نام شرکت',null=True,blank=True)

    def __str__(self):
        return f'اطلاعات تماس برای {self.page.title}'

    class Meta:
        verbose_name = _('اطلاعات تماس')
        verbose_name_plural = _('اطلاعات تماس')

class PhoneNumber(models.Model):
    """
    برای ذخیره چندین شماره تلفن (ثابت و همراه).
    """
    contact_info = models.ForeignKey(ContactInfo, on_delete=models.CASCADE, related_name='phone_numbers', verbose_name=_('بخش تماس'))
    number = models.CharField(max_length=20, verbose_name=_('شماره تلفن'))
    is_landline = models.BooleanField(default=False, verbose_name=_('آیا تلفن ثابت است؟'))

    def __str__(self):
        return self.number

    class Meta:
        verbose_name = _('شماره تلفن')
        verbose_name_plural = _('شماره‌های تلفن')

class Email(models.Model):
    """
    برای ذخیره چندین آدرس ایمیل.
    """
    contact_info = models.ForeignKey(ContactInfo, on_delete=models.CASCADE, related_name='emails', verbose_name=_('بخش تماس'))
    email_address = models.EmailField(verbose_name=_('آدرس ایمیل'))

    def __str__(self):
        return self.email_address

    class Meta:
        verbose_name = _('ایمیل')
        verbose_name_plural = _('ایمیل‌ها')


class PortfolioItem(BaseModel):
    """
    مدل نمونه کارها با قابلیت دسته‌بندی بر اساس نوع شغل.
    """

    class WorkType(models.TextChoices):
        # فناوری و وب
        WEB_DESIGN = 'WD', _('طراحی وب')
        GRAPHIC_DESIGN = 'GD', _('طراحی گرافیک')
        SEO = 'SE', _('سئو و بهینه‌سازی')
        CONTENT_CREATION = 'CC', _('تولید محتوا')
        APP_DEVELOPMENT = 'AD', _('توسعه اپلیکیشن')
        SOFTWARE_DEVELOPMENT = 'SD', _('توسعه نرم‌افزار')
        IT_SUPPORT = 'IT', _('پشتیبانی IT')
        CYBER_SECURITY = 'CS', _('امنیت سایبری')
        DATA_SCIENCE = 'DS', _('علم داده و هوش مصنوعی')
        GAME_DEVELOPMENT = 'GDV', _('توسعه بازی')

        # بازاریابی و تبلیغات
        MARKETING = 'MK', _('بازاریابی')
        DIGITAL_MARKETING = 'DM', _('دیجیتال مارکتینگ')
        ADVERTISING = 'ADVT', _('تبلیغات')
        SOCIAL_MEDIA = 'SM', _('مدیریت شبکه‌های اجتماعی')
        SALES = 'SL', _('فروش')

        # هنر و رسانه
        PHOTOGRAPHY = 'PH', _('عکاسی')
        VIDEOGRAPHY = 'VD', _('فیلم‌برداری')
        MUSIC = 'MU', _('موسیقی و صدا')
        WRITING = 'WR', _('نویسندگی و ترجمه')
        ILLUSTRATION = 'IL', _('تصویرسازی')
        ANIMATION = 'AN', _('انیمیشن و موشن گرافیک')

        # آموزش و پژوهش
        TEACHING = 'TE', _('آموزش و تدریس')
        RESEARCH = 'RS', _('تحقیق و پژوهش')
        TRAINING = 'TR', _('آموزش سازمانی')

        # مشاوره و مدیریت
        BUSINESS_CONSULTING = 'BC', _('مشاوره کسب‌وکار')
        PROJECT_MANAGEMENT = 'PM', _('مدیریت پروژه')
        FINANCE = 'FN', _('مالی و حسابداری')
        LAW = 'LW', _('حقوقی و مشاوره قانونی')
        HR = 'HR', _('منابع انسانی')

        # خدمات و صنایع
        MEDICAL = 'MD', _('پزشکی و سلامت')
        ENGINEERING = 'EN', _('مهندسی')
        ARCHITECTURE = 'AR', _('معماری')
        CONSTRUCTION = 'CN', _('ساختمان و عمران')
        MANUFACTURING = 'MF', _('تولید و صنعت')
        LOGISTICS = 'LG', _('حمل‌ونقل و لجستیک')
        HOSPITALITY = 'HP', _('هتل و گردشگری')
        BEAUTY = 'BT', _('زیبایی و آرایشگری')
        CULINARY = 'CL', _('آشپزی و شیرینی‌پزی')
        AGRICULTURE = 'AG', _('کشاورزی')
        HANDICRAFTS = 'HC', _('صنایع دستی')

        # عمومی
        OTHER = 'OT', _('سایر')


    pages = models.ManyToManyField(LandingPage, related_name='portfolio_items', verbose_name=_('نمایش در صفحات'), blank=True)
    title = models.CharField(max_length=200, verbose_name=_('عنوان نمونه کار'))
    description = models.TextField(verbose_name=_('توضیحات'))
    upload_file = FileUpload('images','Footer')
    image = models.FileField(upload_to=upload_file.upload_to, verbose_name=_('تصویر نمونه کار'), validators=[validate_image_or_svg])
    link = models.URLField(verbose_name=_('لینک نمونه کار'), blank=True)
    link_title = models.CharField(max_length=100, verbose_name=_('عنوان لینک'), blank=True, default='مشاهده پروژه')
    like = models.CharField(max_length=100, verbose_name=_('لایک '), blank=True, default='مشاهده پروژه')
    comment = models.CharField(max_length=100, verbose_name=_('لایک '), blank=True, default='مشاهده پروژه')
    work_type = models.CharField(max_length=100, choices=WorkType.choices, default=WorkType.WEB_DESIGN, verbose_name=_('نوع نمونه کار'))


    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('نمونه کار')
        verbose_name_plural = _('نمونه کارها')





class Music(BaseModel):
    """
    مدل برای ذخیره موزیک‌های مربوط به هر لندینگ پیج.
    """
    page = models.ForeignKey(LandingPage, on_delete=models.CASCADE, related_name='musics', verbose_name=_('صفحه مرجع'))
    title = models.CharField(max_length=255, verbose_name=_('عنوان موزیک'))
    artist = models.CharField(max_length=255, verbose_name=_('نام هنرمند'), blank=True)
    upload_file = FileUpload('music','audio')
    audio_file = models.FileField(upload_to=upload_file.upload_to, verbose_name=_('فایل صوتی'))
    duration = models.DurationField(verbose_name=_('مدت زمان'), blank=True, null=True)
    order = models.PositiveIntegerField(default=0, verbose_name=_('ترتیب نمایش'))
    upload_file = FileUpload('landing','music')
    image = models.FileField(null=True,blank=True,upload_to=upload_file.upload_to, verbose_name=_('تصویر نمونه کار'), validators=[validate_image_or_svg])
    description = RichTextUploadingField(verbose_name=_('توضیحات اصلی (ادیتور)'), config_name='special', blank=True, null=True)
    is_active = models.BooleanField(default=True, verbose_name=_('فعال است؟'))

    def __str__(self):
        return f"{self.title} - {self.artist}" if self.artist else self.title

    class Meta:
        verbose_name = _('موزیک')
        verbose_name_plural = _('موزیک‌ها')
        ordering = ['order']





class SocialMedia(BaseModel):
    page = models.ForeignKey(LandingPage, on_delete=models.CASCADE, related_name='social_medias', verbose_name=_('صفحه مرجع'))
    name = models.CharField(max_length=50, verbose_name=_('نام شبکه'))
    link = models.URLField(verbose_name=_('لینک'))
    icon = models.TextField(verbose_name=_('آیکون (کلاس یا کد SVG)'), blank=True)
    order = models.PositiveIntegerField(default=0, verbose_name=_('ترتیب نمایش'))

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _('شبکه اجتماعی')
        verbose_name_plural = _('شبکه‌های اجتماعی')
        ordering = ['order']

class GalleryItem(BaseModel):
    page = models.ForeignKey(LandingPage, on_delete=models.CASCADE, related_name='gallery_items', verbose_name=_('صفحه مرجع'))
    title = models.CharField(max_length=200, verbose_name=_('عنوان تصویر'), blank=True)
    description = models.TextField(verbose_name=_('توضیح'), blank=True)
    upload_file = FileUpload('images','Footer')
    image = models.FileField(upload_to=upload_file.upload_to, validators=[validate_image_or_svg], verbose_name=_('تصویر'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('ترتیب نمایش'))

    def __str__(self):
        return self.title or f'تصویر {self.page.title}'

    class Meta:
        verbose_name = _('آیتم گالری')
        verbose_name_plural = _('آیتم‌های گالری')
        ordering = ['order']

class TeamMember(BaseModel):
    page = models.ForeignKey(LandingPage, on_delete=models.CASCADE, related_name='team_members', verbose_name=_('صفحه مرجع'))
    name = models.CharField(max_length=100, verbose_name=_('نام'))
    role = models.CharField(max_length=100, verbose_name=_('سمت'))
    bio = models.TextField(verbose_name=_('بیوگرافی کوتاه'), blank=True)
    upload_file = FileUpload('images','Footer')
    photo = models.FileField(upload_to=upload_file.upload_to, validators=[validate_image_or_svg], verbose_name=_('عکس'))
    linkedin = models.URLField(verbose_name=_('لینکدین'), blank=True)
    twitter = models.URLField(verbose_name=_('توییتر'), blank=True)
    instagram = models.URLField(verbose_name=_('اینستاگرام'), blank=True)
    order = models.PositiveIntegerField(default=0, verbose_name=_('ترتیب نمایش'))

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _('عضو تیم')
        verbose_name_plural = _('اعضای تیم')
        ordering = ['order']

class PartnerBrand(BaseModel):
    page = models.ForeignKey(LandingPage, on_delete=models.CASCADE, related_name='partners', verbose_name=_('صفحه مرجع'))
    name = models.CharField(max_length=200, verbose_name=_('نام برند'))
    upload_file = FileUpload('images','Footer')
    logo = models.FileField(upload_to=upload_file.upload_to, validators=[validate_image_or_svg], verbose_name=_('لوگو'))
    link = models.URLField(verbose_name=_('لینک سایت'), blank=True)
    order = models.PositiveIntegerField(default=0, verbose_name=_('ترتیب نمایش'))

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _('برند/مشتری')
        verbose_name_plural = _('برندها/مشتریان')
        ordering = ['order']

class Banner(BaseModel):
    POSITION_CHOICES = [
        ('top', _('بالا')),
        ('middle', _('وسط')),
        ('bottom', _('پایین')),
    ]
    page = models.ForeignKey(LandingPage, on_delete=models.CASCADE, related_name='banners', verbose_name=_('صفحه مرجع'))
    title = models.CharField(max_length=200, verbose_name=_('عنوان'))
    text = models.TextField(verbose_name=_('متن'))
    upload_file = FileUpload('images','Footer')
    image = models.FileField(upload_to=upload_file.upload_to, validators=[validate_image_or_svg], verbose_name=_('تصویر'), blank=True, null=True)
    link = models.URLField(verbose_name=_('لینک'), blank=True)
    position = models.CharField(max_length=10, choices=POSITION_CHOICES, default='top', verbose_name=_('موقعیت'))
    is_active = models.BooleanField(default=True, verbose_name=_('فعال است؟'))
    order = models.PositiveIntegerField(default=0, verbose_name=_('ترتیب نمایش'))

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('بنر / اعلامیه')
        verbose_name_plural = _('بنرها / اعلامیه‌ها')
        ordering = ['order']

class Slider(BaseModel):
    """
    اسلایدر کلی که می‌تواند چندین اسلاید داشته باشد.
    """
    POSITION_CHOICES = [
        ('top', _('بالا')),
        ('middle', _('وسط')),
        ('bottom', _('پایین')),
        ('custom', _('سفارشی')),
    ]

    page = models.ForeignKey(
        LandingPage,
        on_delete=models.CASCADE,
        related_name='sliders',
        verbose_name=_('صفحه مرجع')
    )
    title = models.CharField(max_length=200, verbose_name=_('عنوان اسلایدر'))
    position = models.CharField(
        max_length=10,
        choices=POSITION_CHOICES,
        default='top',
        verbose_name=_('موقعیت نمایش')
    )
    is_active = models.BooleanField(default=True, verbose_name=_('فعال است؟'))

    def __str__(self):
        return f"اسلایدر {self.title} برای {self.page.title}"

    class Meta:
        verbose_name = _('اسلایدر')
        verbose_name_plural = _('اسلایدرها')


class Slide(BaseModel):
    """
    هر اسلاید داخل یک اسلایدر.
    """
    slider = models.ForeignKey(
        Slider,
        on_delete=models.CASCADE,
        related_name='slides',
        verbose_name=_('اسلایدر')
    )
    upload_file = FileUpload('images','Slider')
    image = models.FileField(
        upload_to=upload_file.upload_to,
        validators=[validate_image_or_svg],
        verbose_name=_('تصویر'),
        blank=True,
        null=True
    )
    title = models.CharField(max_length=200, verbose_name=_('عنوان'), blank=True)
    description = models.TextField(verbose_name=_('توضیحات'), blank=True)
    button_text = models.CharField(max_length=100, verbose_name=_('متن دکمه'), blank=True)
    button_link = models.URLField(verbose_name=_('لینک دکمه'), blank=True)
    order = models.PositiveIntegerField(default=0, verbose_name=_('ترتیب نمایش'))
    is_active = models.BooleanField(default=True, verbose_name=_('فعال است؟'))

    def __str__(self):
        return self.title or f"اسلاید {self.id}"

    class Meta:
        verbose_name = _('اسلاید')
        verbose_name_plural = _('اسلایدها')
        ordering = ['order']


class Section(models.Model):
    class SectionType(models.TextChoices):
        SLIDER = "slider", "اسلایدر"
        PLAN = "plan", "پلن‌ها"
        COMMENT = "comment", "نظرات"
        FAQ = "faq", "سوالات متداول"
        HORIZONTAL = "horizontal_boxes", "باکس افقی"
        PORTFOLIO = "portfolio_items", "نمونه کارها"
        TM = "tm", "تیم"
        DYNAMIC = "dynamic_boxes", "باکس داینامیک"
        brand = "brand", "نمایش برند "

    landing = models.ForeignKey("LandingPage", on_delete=models.CASCADE, related_name="sections")
    section_type = models.CharField(max_length=50, choices=SectionType.choices)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]
        verbose_name='سکشن بندی ها'

    def __str__(self):
        return f"{self.landing.title} - {self.get_section_type_display()}"


