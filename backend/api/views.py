from django.http import JsonResponse
import json

def api(request, *args, **kwargs):

    data = {}

    # Parse JSON body safely
    
    if request.body:
        try:
            data = json.loads(request.body.decode("utf-8"))
        except json.JSONDecodeError:
            data = {}

    data["query_params"] = dict(request.GET)
    data["post_data"] = dict(request.POST)
    data["headers"] = dict(request.headers)
    data["content_type"] = request.content_type
    data["method"] = request.method

    return JsonResponse(data, safe=False)
