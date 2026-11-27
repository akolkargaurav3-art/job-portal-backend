import django_filters
from .models import Job

class JobFilter(django_filters.FilterSet):
    min_salary = django_filters.NumberFilter(field_name="salary", lookup_expr="gte")
    max_salary = django_filters.NumberFilter(field_name="salary", lookup_expr="lte")
    email = django_filters.CharFilter(field_name="contact_email", lookup_expr="icontains")
    class Meta:
        model = Job
        fields = ["location", "company", "min_salary", "max_salary", "email"]
