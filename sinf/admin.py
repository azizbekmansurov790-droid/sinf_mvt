from django.contrib import admin
from .models import Student, ClassInfo, Blog, Rasm


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['ism', 'familiya']
    search_fields = ['ism', 'familiya']
    ordering = ['familiya', 'ism']

    fields = ('ism', 'familiya')


@admin.register(ClassInfo)
class ClassInfoAdmin(admin.ModelAdmin):
    list_display = ['sinf_nomi', 'oquvchilar_soni', 'yaratilgan_sana']
    list_filter = ['yaratilgan_sana']
    search_fields = ['sinf_nomi']

    fieldsets = (
        ('Sinf ma\'lumotlari', {
            'fields': ('sinf_nomi', 'oquvchilar_soni')
        }),
    )


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ['sarlavha', 'muallif', 'yaratilgan_sana', 'yangilangan_sana']
    list_filter = ['yaratilgan_sana', 'muallif']
    search_fields = ['sarlavha', 'muallif', 'matn']
    ordering = ['-yaratilgan_sana']
    date_hierarchy = 'yaratilgan_sana'

    fieldsets = (
        ('Asosiy ma\'lumotlar', {
            'fields': ('sarlavha', 'muallif')
        }),
        ('Kontent', {
            'fields': ('matn', 'rasm')
        }),
    )


@admin.register(Rasm)
class RasmAdmin(admin.ModelAdmin):
    list_display = ['nom', 'created', 'rasm_preview']
    search_fields = ['nom']
    ordering = ['-created']
    readonly_fields = ['rasm_preview']

    def rasm_preview(self, obj):
        if obj.rasm:
            return f'<img src="{obj.rasm.url}" width="100" height="100" style="object-fit: cover; border-radius: 5px;" />'
        return "Rasm yo'q"

    rasm_preview.short_description = 'Ko\'rinish'
    rasm_preview.allow_tags = True


# Admin panel sarlavhalarini o'zgartirish
admin.site.site_header = "8-G Sinf Boshqaruv Paneli"
admin.site.site_title = "8-G Sinf Admin"
admin.site.index_title = "Bosh Sahifa"