import math
import requests

from decimal import Decimal
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt

from .models import RentSession


@csrf_exempt
def finish_rent(request, session_id):
    if request.method != 'POST':
        return JsonResponse({'error': 'Требуется POST-запрос'}, status=405)

    try:
        session = RentSession.objects.get(id=session_id)
    except RentSession.DoesNotExist:
        return JsonResponse({'error': 'Поездка не найдена'}, status=404)

    if session.end_time is not None:
        return JsonResponse({'error': 'Поездка уже завершена'}, status=400)

    end_time = timezone.now()

    seconds = (end_time - session.start_time).total_seconds()
    minutes = math.ceil(seconds / 60)

    if minutes <= 0:
        return JsonResponse({'error': 'Некорректная длительность поездки'}, status=400)

    data = {
        'transport_type': session.transport.transport_type,
        'minutes': minutes,
        'hour': end_time.hour,
    }

    try:
        response = requests.post(
            'http://127.0.0.1:5000/calculate',
            json=data,
            timeout=5
        )
        response.raise_for_status()
        result = response.json()
        cost = Decimal(str(result['total_cost']))

    except (requests.RequestException, ValueError, KeyError):
        return JsonResponse(
            {'error': 'Ошибка сервиса тарификации'},
            status=503
        )

    session.end_time = end_time
    session.total_cost = cost
    session.save()

    return JsonResponse({
        'message': 'Поездка успешно завершена',
        'minutes': minutes,
        'total_cost': str(session.total_cost)
    })
