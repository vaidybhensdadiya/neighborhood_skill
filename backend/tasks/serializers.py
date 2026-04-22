from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    requester_name = serializers.SerializerMethodField(read_only=True)
    skill_name = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'skill_required',
                  'skill_name', 'requester', 'requester_name',
                  'helper', 'status', 'credits_offered',
                  'scheduled_time', 'location_text',
                  'created_at', 'completed_at']
        read_only_fields = ['requester', 'status', 
                           'created_at', 'completed_at']
        extra_kwargs = {
            'scheduled_time': {'required': False, 'allow_null': True},
            'location_text': {'required': False, 
                             'allow_blank': True, 'default': ''},
            'helper': {'required': False, 'allow_null': True},
            'skill_required': {'required': False, 'allow_null': True},
        }

    def get_requester_name(self, obj):
        try:
            return obj.requester.name if obj.requester else ''
        except:
            return ''

    def get_skill_name(self, obj):
        try:
            return obj.skill_required.name if obj.skill_required else ''
        except:
            return ''
