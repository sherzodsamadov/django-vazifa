# library/middleware.py
import time


class RequestTimingMiddleware:
    """So'rov manzili (request.path) va bajarilish vaqtini konsolga chiqaruvchi middleware."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.perf_counter()
        response = self.get_response(request)
        elapsed_ms = (time.perf_counter() - start_time) * 1000
        print(f"[Middleware] Manzil: {request.path} | Vaqt: {elapsed_ms:.2f} ms")
        return response