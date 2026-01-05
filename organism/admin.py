from django.contrib import admin
from .models import Organism, Affectation, OrganismEmployee, Position

class PositionAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'salary_grade', 'isActive', 'createdAt')
    search_fields = ('name', 'code', 'description')
    list_filter = ('isActive', 'createdAt')
    fieldsets = (
        ('Position Information', {
            'fields': ('name', 'code', 'description')
        }),
        ('Additional Details', {
            'fields': ('salary_grade', 'isActive')
        }),
        ('Timestamps', {
            'fields': ('createdAt', 'updatedAt'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('createdAt', 'updatedAt')

class OrganismEmployeeInline(admin.TabularInline):
    model = OrganismEmployee
    extra = 1
    fields = ('firstName', 'lastName', 'position', 'email', 'phoneNumber', 'isActive')
    raw_id_fields = ('position',)

class OrganismAdmin(admin.ModelAdmin):
    inlines = [OrganismEmployeeInline]
    list_display = ('ministry', 'province', 'department', 'service', 'telephone', 'createdAt')
    search_fields = ('ministry', 'province', 'department', 'service')
    list_filter = ('ministry', 'province', 'createdAt')

class OrganismEmployeeAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'position', 'organism', 'email', 'phoneNumber', 'isActive', 'createdAt')
    search_fields = ('firstName', 'lastName', 'email', 'organism__service')
    list_filter = ('position', 'isActive', 'organism', 'createdAt')
    fieldsets = (
        ('Personal Information', {
            'fields': ('firstName', 'lastName', 'email', 'phoneNumber', 'nationalId', 'address')
        }),
        ('Organization', {
            'fields': ('organism', 'position')
        }),
        ('Status', {
            'fields': ('isActive',)
        }),
        ('Timestamps', {
            'fields': ('createdAt', 'updatedAt'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('createdAt', 'updatedAt')
    raw_id_fields = ('position',)

admin.site.register(Position, PositionAdmin)
admin.site.register(Organism, OrganismAdmin)
admin.site.register(Affectation)
admin.site.register(OrganismEmployee, OrganismEmployeeAdmin)
