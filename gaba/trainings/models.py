from django.db import models

class Formation(models.Model):
    titre = models.CharField(max_length=150)
    description = models.TextField()
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='formations/')
    class Meta:
        verbose_name = 'Formation'
        verbose_name_plural = 'Formations'
    def __str__(self):
        return self.titre

class Module(models.Model):
    formation = models.ForeignKey(Formation, related_name="modules", on_delete=models.CASCADE)
    titre = models.CharField(max_length=150)
    class Meta:
        verbose_name = 'Module'
        verbose_name_plural = 'Modules'
    def __str__(self):
        return self.titre

class Chapitre(models.Model):
    module = models.ForeignKey(Module, related_name="chapitres", on_delete=models.CASCADE)
    titre = models.CharField(max_length=150)
    video = models.FileField(upload_to='videos/', null=True, blank=True)
    texte = models.TextField()
    class Meta:
        verbose_name = 'Chapitre'
        verbose_name_plural = 'Chapitres'
    def __str__(self):
        return self.titre

class Abonnement(models.Model):
    user = models.ForeignKey('accounts.CustomUser', on_delete=models.CASCADE)
    formation = models.ForeignKey(Formation, on_delete=models.CASCADE)
    date_abonnement = models.DateTimeField(auto_now_add=True)
    class Meta:
        verbose_name = 'Abonnement'
        verbose_name_plural = 'Abonnements'
    def __str__(self):
     return f"{self.user.username} - {self.formation.titre}"

class Evenement(models.Model):
    titre = models.CharField(max_length=150)
    description = models.TextField()
    date = models.DateTimeField()
    image = models.ImageField(upload_to='evenements/')
    class Meta:
        verbose_name = 'Evenement'
        verbose_name_plural = 'Evenements'
    def __str__(self):
        return self.titre

class Paiement(models.Model):
    user = models.ForeignKey('accounts.CustomUser', on_delete=models.CASCADE)
    formation = models.ForeignKey(Formation, on_delete=models.CASCADE)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    reference = models.CharField(max_length=100)
    date = models.DateTimeField(auto_now_add=True)
    statut = models.CharField(max_length=20, default='en_attente')

    def __str__(self):
        return self.montant

    
