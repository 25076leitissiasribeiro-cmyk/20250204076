from django.db import models


class Profile(models.Model):
    full_name = models.CharField("Naran kompletu", max_length=150)
    profession = models.CharField("Profisaun/títulu", max_length=150, blank=True)
    introduction = models.TextField("Introdusaun badak", blank=True)
    biography = models.TextField("Biografia", blank=True)
    birth_date = models.DateField("Data moris", null=True, blank=True)
    birthplace = models.CharField("Fatin moris", max_length=150, blank=True)
    email = models.EmailField("Email", blank=True)
    phone = models.CharField("Telefone", max_length=30, blank=True)
    photo = models.ImageField("Fotografia perfil", upload_to="profile/", blank=True, null=True)

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"

    def __str__(self):
        return self.full_name


class Education(models.Model):
    institution = models.CharField("Instituisaun", max_length=200)
    level = models.CharField("Nivel edukasaun", max_length=120)
    start_year = models.PositiveIntegerField("Tinan hahú")
    end_year = models.PositiveIntegerField("Tinan remata", null=True, blank=True)
    description = models.TextField("Deskrisaun", blank=True)

    class Meta:
        ordering = ["-start_year"]

    def __str__(self):
        return f"{self.institution} - {self.level}"


class Skill(models.Model):
    name = models.CharField("Naran skill", max_length=100)
    proficiency = models.PositiveIntegerField("Nivel (%)", default=70, help_text="Hatama valor 0 to'o 100.")
    description = models.CharField("Deskrisaun", max_length=200, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Project(models.Model):
    name = models.CharField("Naran projetu", max_length=180)
    description = models.TextField("Deskrisaun projetu")
    image = models.ImageField("Fotografia projetu", upload_to="projects/", blank=True, null=True)
    technologies = models.CharField("Teknolojia ne'ebé uza", max_length=250, blank=True)
    project_url = models.URLField("Link projetu", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.name


class Experience(models.Model):
    company = models.CharField("Instituisaun/empresa", max_length=180)
    position = models.CharField("Kargu servisu", max_length=150)
    start_date = models.DateField("Data hahú")
    end_date = models.DateField("Data remata", null=True, blank=True)
    description = models.TextField("Deskrisaun esperiénsia", blank=True)

    class Meta:
        ordering = ["-start_date"]

    def __str__(self):
        return f"{self.position} - {self.company}"


class ContactMessage(models.Model):
    name = models.CharField("Naran visitante", max_length=120)
    email = models.EmailField("Email visitante")
    subject = models.CharField("Assuntu", max_length=180)
    message = models.TextField("Mensajen")
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField("Lee ona", default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Contact message"
        verbose_name_plural = "Contact messages"

    def __str__(self):
        return f"{self.name} - {self.subject}"
