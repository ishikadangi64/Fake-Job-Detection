from django.shortcuts import render
from .ml.predict import predict_job
from .ml.risk_analysis import analyze_risk
from .ml.evaluate_model import get_metrics

def index(request):
    context = {}

    # Always load metrics
    context.update(get_metrics())

    if request.method == "POST":
        text = request.POST.get("job_text", "").strip()

        if text:
            label, prob = predict_job(text)
            risk, flags = analyze_risk(text)

            if ("bank" in text.lower() or "aadhaar" in text.lower()) and "whatsapp" in text.lower():
                label = "FAKE"
            elif risk >= 50:
                label = "FAKE"
            

           # final_score = round((prob + risk) / 2, 2)
            #final_score=max(prob,risk)
            final_score = round((0.4 * prob) + (0.6 * risk), 2)

            context.update({
                "job_text": text,
                "label": label,
                "prob": prob,
                "risk": risk,
                "flags": flags,
                "final_score": final_score
            })
        else:
            context["error"] = "⚠️ Please enter job description"

    return render(request, "detector/index.html", context)