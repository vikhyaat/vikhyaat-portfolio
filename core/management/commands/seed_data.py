from django.core.management.base import BaseCommand

from core.models import Certification, EducationEntry, Profile, SkillCategory, Skill


class Command(BaseCommand):
    help = 'Seeds the database with initial portfolio content (safe to re-run).'

    def handle(self, *args, **options):
        profile, created = Profile.objects.get_or_create(pk=1)
        if created:
            self.stdout.write(self.style.SUCCESS('Created Profile.'))
        else:
            self.stdout.write('Profile already exists, leaving it as-is.')

        skills_data = {
            'Programming Languages': ['Python', 'SQL'],
            'Libraries & Frameworks': ['NumPy', 'Pandas', 'Matplotlib', 'Seaborn', 'Scikit-learn', 'Django', 'Flask'],
            'Machine Learning': [
                'Linear Regression', 'Logistic Regression', 'SVM', 'Decision Trees',
                'Random Forest', 'Naive Bayes', 'KNN', 'K-Means', 'Hierarchical Clustering',
            ],
            'Deep Learning': ['Neural Networks', 'CNN', 'RNN', 'Transformers (Fundamentals)'],
            'AI Concepts': [
                'Intelligent Agents', 'Search Algorithms', 'Knowledge Representation', 'Bayesian Reasoning',
            ],
            'Data Science': [
                'Data Cleaning', 'Feature Engineering', 'EDA', 'Model Evaluation',
                'Cross Validation', 'Statistical Analysis',
            ],
            'Tools & Platforms': ['Jupyter Notebook', 'Google Colab', 'Git', 'GitHub', 'VS Code', 'MS Excel'],
        }

        for order, (cat_name, skills) in enumerate(skills_data.items()):
            cat, _ = SkillCategory.objects.get_or_create(name=cat_name, defaults={'order': order})
            for s_order, skill_name in enumerate(skills):
                Skill.objects.get_or_create(category=cat, name=skill_name, defaults={'order': s_order})

        self.stdout.write(self.style.SUCCESS('Seeded skill categories.'))

        Certification.objects.get_or_create(
            title='Python',
            issuer='Kaggle',
            defaults={
                'url': 'https://www.kaggle.com/learn/certification/vikhyaat19/python',
                'in_progress': False,
                'date_earned': 'Completed',
                'order': 0,
            },
        )
        Certification.objects.get_or_create(
            title='AI/ML Course',
            issuer='MITS Academy',
            defaults={'in_progress': True, 'date_earned': 'In Progress', 'order': 1},
        )
        self.stdout.write(self.style.SUCCESS('Seeded certifications.'))

        EducationEntry.objects.get_or_create(
            degree='Master of Computer Applications (MCA) — AI & ML',
            institution='Guru Nanak Dev University, Amritsar',
            defaults={'duration': 'Pursuing', 'detail': '', 'order': 0},
        )
        EducationEntry.objects.get_or_create(
            degree='Bachelor of Computer Applications (BCA)',
            institution='Guru Nanak Dev University, Amritsar',
            defaults={'duration': '2023 — 2026', 'detail': 'CGPA: 7.0', 'order': 1},
        )
        self.stdout.write(self.style.SUCCESS('Seeded education.'))

        self.stdout.write(self.style.SUCCESS('Done. Run "python manage.py createsuperuser" to log into /admin/.'))
