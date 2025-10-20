from rest_framework import serializers

from .models import SingleRun

class SingleRunSerializer(serializers.ModelSerializer):
    class Meta:
        model = SingleRun
        fields = ('__all__')