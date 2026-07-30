from django.core.exceptions import ValidationError
from django.db import models


class Profile(models.Model):
    """
    Singleton-style model holding the site owner's core info.
    There should only ever be one row — edit it from /admin/.
    """
    name = models.CharField(max_length=100, default='Vikhyaat Vias')
    role = models.CharField(
        max_length=150,
        default='AI/ML Enthusiast & Aspiring Machine Learning Engineer',
        help_text="Shown under your name in the hero, e.g. 'AI/ML Enthusiast & Aspiring ML Engineer'."
    )
    tagline = models.CharField(
        max_length=220,
        default=(
            'BCA graduate pursuing an MCA in AI & ML, building practical '
            'machine learning projects with Python, NumPy, and Scikit-learn.'
        ),
        help_text='One or two lines shown in the hero section.'
    )
    about = models.TextField(
        default=(
            'I\'m a motivated and detail-oriented BCA graduate with a strong foundation in Python '
            'programming, data structures, and core computer applications concepts, currently '
            'pursuing an MCA specializing in AI & ML. I have hands-on knowledge of machine learning '
            'algorithms and data analysis libraries such as NumPy, Pandas, and Matplotlib, built '
            'through academic coursework and self-driven learning. I\'m looking for an entry-level '
            'opportunity in AI/ML or software development to apply my technical skills, contribute '
            'to meaningful projects, and grow as a computer applications professional.'
        )
    )
    photo = models.ImageField(upload_to='profile/', blank=True, null=True)
    email = models.EmailField(default='vikhyaatvias@gmail.com')
    phone = models.CharField(max_length=20, blank=True, default='+91 8968999476')
    location = models.CharField(max_length=100, blank=True, default='Amritsar, Punjab, India')
    github_url = models.URLField(blank=True, default='https://github.com/vikhyaat')
    linkedin_url = models.URLField(
        blank=True,
        default='https://linkedin.com/in/vikhyaat-vias-a69744412'
    )
    kaggle_url = models.URLField(
        blank=True,
        default='https://www.kaggle.com/learn/certification/vikhyaat19/python'
    )
    resume_file = models.FileField(
        upload_to='resume/', blank=True, null=True,
        help_text='Optional: upload a PDF résumé to power the "Download Résumé" button.'
    )

    class Meta:
        verbose_name = 'Profile (site owner info)'
        verbose_name_plural = 'Profile (site owner info)'

    def save(self, *args, **kwargs):
        if not self.pk and Profile.objects.exists():
            raise ValidationError('Only one Profile instance is allowed. Edit the existing one.')
        return super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class SkillCategory(models.Model):
    name = models.CharField(max_length=80)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = 'Skill categories'

    def __str__(self):
        return self.name


class Skill(models.Model):
    category = models.ForeignKey(SkillCategory, related_name='skills', on_delete=models.CASCADE)
    name = models.CharField(max_length=60)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return f'{self.name} ({self.category.name})'


class Project(models.Model):
    title = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, blank=True)
    short_description = models.CharField(max_length=240)
    description = models.TextField(
        blank=True,
        help_text='Longer description / key features. One point per line — each line becomes a bullet.'
    )
    tech_stack = models.CharField(
        max_length=300,
        help_text='Comma separated, e.g. "Python, Django, Scikit-learn, PostgreSQL"'
    )
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    image = models.ImageField(
        upload_to='projects/', blank=True, null=True,
        help_text='Optional screenshot/thumbnail.'
    )
    featured = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def tech_list(self):
        return [t.strip() for t in self.tech_stack.split(',') if t.strip()]

    def feature_list(self):
        return [line.strip() for line in self.description.splitlines() if line.strip()]

    def __str__(self):
        return self.title


class Certification(models.Model):
    title = models.CharField(max_length=150)
    issuer = models.CharField(max_length=120)
    url = models.URLField(blank=True)
    in_progress = models.BooleanField(default=False)
    date_earned = models.CharField(
        max_length=40, blank=True,
        help_text='Free text, e.g. "2025" or "In Progress"'
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class EducationEntry(models.Model):
    degree = models.CharField(max_length=150)
    institution = models.CharField(max_length=150)
    duration = models.CharField(max_length=60)
    detail = models.CharField(max_length=150, blank=True, help_text='e.g. "CGPA: 7.0"')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name_plural = 'Education entries'

    def __str__(self):
        return f'{self.degree} — {self.institution}'


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} <{self.email}> — {self.created_at:%d %b %Y}'
