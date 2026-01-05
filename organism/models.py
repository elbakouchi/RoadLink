from django.db import models


class Position(models.Model):
    """Position/Role model for organization employees"""
    name = models.CharField("Nom du poste", max_length=100, unique=True)
    code = models.CharField("Code", max_length=20, unique=True, help_text="Short code for position (e.g., WALI, CAID)")
    description = models.TextField("Description", blank=True, default="")
    salary_grade = models.CharField("Classe salariale", max_length=50, blank=True, default="")
    isActive = models.BooleanField("Actif", default=True)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Poste"
        verbose_name_plural = "Postes"
        ordering = ("name",)
    
    def __str__(self):
        return self.name


class Affectation(models.Model):
    name = models.CharField("Intitulé", max_length=150, blank=False)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Affectation"
        verbose_name_plural = "Affectations"
        ordering = ("-createdAt",)

    def __str__(self):
        return self.name


class Organism(models.Model):
    ministry = models.CharField("Ministère de tutelle", max_length=50, default="Ministère de l'intérieur", blank=True)
    province = models.CharField("Province", max_length=50, default="", blank=True)
    department = models.CharField("Département", max_length=70, default="", blank=True)
    service = models.CharField("Service", max_length=50, default="", blank=True)
    telephone = models.CharField("Téléphone", max_length=15, default="", blank=True)
    fax = models.CharField(max_length=15, default="", blank=True)
    address = models.CharField("Adresse", max_length=200, default="", blank=True)
    description = models.TextField("Description", default="", blank=True)
    logo = models.ImageField(upload_to="vehicle_image", default="default.png", blank=True)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Organisme"
        verbose_name_plural = "Organismes"
        ordering = ("-createdAt",)

    def __str__(self):
        return "%s  %s  %s" % (self.province, self.department, self.service)


class OrganismEmployee(models.Model):
    """Employee of an organism who can be a beneficiary of missions"""
    
    organism = models.ForeignKey(Organism, on_delete=models.CASCADE, verbose_name="Organisme", related_name="employees")
    firstName = models.CharField("Prénom", max_length=100)
    lastName = models.CharField("Nom", max_length=100)
    email = models.EmailField("Email", blank=True)
    phoneNumber = models.CharField("Téléphone", max_length=20, blank=True)
    position = models.ForeignKey(Position, on_delete=models.PROTECT, verbose_name="Poste")
    address = models.CharField("Adresse", max_length=200, blank=True)
    nationalId = models.CharField("Numéro d'identité", max_length=20, blank=True, unique=True)
    isActive = models.BooleanField("Actif", default=True)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Employé"
        verbose_name_plural = "Employés"
        ordering = ("-createdAt",)
        unique_together = ('organism', 'email')
    
    def __str__(self):
        return f"{self.firstName} {self.lastName} - {self.position.name} ({self.organism})"
    
    @property
    def full_name(self):
        return f"{self.firstName} {self.lastName}"
