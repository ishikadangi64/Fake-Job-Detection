from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .ml.predict import predict_job
from .ml.risk_analysis import analyze_risk

@api_view(['POST'])
def analyze_job(request):
    job_text = request.data.get("job_text", "")

    if not job_text:
        return Response(
            {"error": "job_text is required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    label, probability = predict_job(job_text)
    risk_score, red_flags = analyze_risk(job_text)

    return Response({
        "prediction": label,
        "scam_probability_percent": probability,
        "risk_score_percent": risk_score,
        "red_flags": red_flags
    })
