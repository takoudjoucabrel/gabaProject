from django.contrib import admin
from .models import Formation, Module, Chapitre, Abonnement, Evenement, Paiement


admin.site.register(Formation)
admin.site.register(Module)
admin.site.register(Chapitre)
admin.site.register(Abonnement)
admin.site.register(Paiement)

@admin.register(Evenement)
class EvenementAdmin(admin.ModelAdmin):
    list_display = ('titre', 'date')
    search_fields = ('titre', 'description')
    list_filter = ('date',)
