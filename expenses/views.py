from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Sum
from .models import Expense

@api_view(['GET'])
def expense_summary(request):
    summary = Expense.objects.values('category__name').annotate(total=Sum('amount'))
    data = {item['category__name']: item['total'] for item in summary}
    return Response(data)
