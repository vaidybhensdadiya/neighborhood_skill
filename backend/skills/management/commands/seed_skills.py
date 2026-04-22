from django.core.management.base import BaseCommand
from skills.models import Skill

class Command(BaseCommand):
    help = 'Seed skills data'

    def handle(self, *args, **kwargs):
        skills = [
            {'name': 'Plumbing', 'category': 'Home', 'icon': '🔧'},
            {'name': 'Electrical Work', 'category': 'Home', 'icon': '⚡'},
            {'name': 'Carpentry', 'category': 'Home', 'icon': '🪚'},
            {'name': 'Painting', 'category': 'Home', 'icon': '🎨'},
            {'name': 'Gardening', 'category': 'Home', 'icon': '🌱'},
            {'name': 'Cleaning', 'category': 'Home', 'icon': '🧹'},
            {'name': 'Math Tutoring', 'category': 'Education', 'icon': '📐'},
            {'name': 'English Tutoring', 'category': 'Education', 'icon': '📚'},
            {'name': 'Science Tutoring', 'category': 'Education', 'icon': '🔬'},
            {'name': 'Music Lessons', 'category': 'Education', 'icon': '🎵'},
            {'name': 'Web Development', 'category': 'Tech', 'icon': '💻'},
            {'name': 'Mobile App Dev', 'category': 'Tech', 'icon': '📱'},
            {'name': 'Computer Repair', 'category': 'Tech', 'icon': '🖥️'},
            {'name': 'Data Entry', 'category': 'Tech', 'icon': '⌨️'},
            {'name': 'Yoga Training', 'category': 'Health', 'icon': '🧘'},
            {'name': 'Cooking Help', 'category': 'Health', 'icon': '🍳'},
            {'name': 'First Aid', 'category': 'Health', 'icon': '🏥'},
            {'name': 'Photography', 'category': 'Creative', 'icon': '📷'},
            {'name': 'Graphic Design', 'category': 'Creative', 'icon': '✏️'},
            {'name': 'Video Editing', 'category': 'Creative', 'icon': '🎬'},
        ]
        for s in skills:
            Skill.objects.get_or_create(
                name=s['name'],
                defaults={'category': s['category'], 'icon': s['icon']}
            )
        self.stdout.write('20 skills seeded successfully!')
