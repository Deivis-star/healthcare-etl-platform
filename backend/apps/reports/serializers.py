from rest_framework import serializers
from .models import Report

class ReportSerializer(serializers.ModelSerializer):
    generated_by_username = serializers.CharField(source='generated_by.username', read_only=True)
    
    class Meta:
        model = Report
        fields = ['id', 'title', 'report_type', 'export_format', 'generated_by', 
                  'generated_by_username', 'created_at', 'file_path', 'description']
        read_only_fields = ['created_at', 'generated_by']
