from rest_framework import serializers
from .models import MicroEvent, ShareLink

class MicroEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = MicroEvent
        fields = "__all__"

class ShareLinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShareLink
        fields = "__all__"