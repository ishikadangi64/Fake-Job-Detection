from django.shortcuts import render
from .ml.predict import predict_job
from .ml.risk_analysis import analyze_risk
from .ml.evaluate_model import get_metrics

def home(request):
    # Get model metrics
    metrics = get_metrics()

    # Initialize variables
    label = None
    prob = None
    risk = None
    flags = None
    job_text = ""

    if request.method == "POST":
        job_text = request.POST.get("job_text", "").strip()

        if job_text:
            # Analyze job text only if input is not empty
            label, prob = predict_job(job_text)
            risk, flags = analyze_risk(job_text)
        else:
            label = "No input provided"
            prob = 0
            risk = 0
            flags = []

    context = {
        "job_text": job_text,
        "label": label,
        "prob": prob,
        "risk": risk,
        "flags": flags,
        **metrics  # Merge metrics dictionary
    }

    return render(request, "detector/index.html", context)


def accuracy_page(request):
    metrics = get_metrics()
    return render(request, "detector/accuracy.html", metrics)
