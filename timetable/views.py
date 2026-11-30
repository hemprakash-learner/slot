from django.shortcuts import render


def timetable(request):
    """Render the semester timetable shown in the reference image."""
    rows = [
        {"time": "8-10", "cells": [
            {"label": "FREE SLOT", "span": 3, "kind": "free"},
            {"label": "PHY", "span": 1, "kind": "class"},
            {"label": "CHE", "span": 1, "kind": "class"},
        ]},
        {"time": "10-12", "cells": [
            {"label": "GER", "span": 1, "kind": "class"},
            {"label": "FREE SLOT", "span": 1, "kind": "free"},
            {"label": "FWAD", "span": 1, "kind": "class"},
            {"label": "FWAD", "span": 1, "kind": "class"},
            {"label": "PHY", "span": 1, "kind": "class"},
        ]},
        {"time": "12-1", "lunch": True},
        {"time": "1-3", "cells": [
            {"label": "FREE SLOT", "span": 2, "kind": "free"},
            {"label": "MAT", "span": 1, "kind": "class"},
            {"label": "MAT", "span": 1, "kind": "class"},
            {"label": "SS", "span": 1, "kind": "class"},
        ]},
        {"time": "3-5", "cells": [
            {"label": "FREE SLOT", "span": 2, "kind": "free"},
            {"label": "GER", "span": 1, "kind": "class"},
            {"label": "CHE", "span": 1, "kind": "class"},
            {"label": "FWAD", "span": 1, "kind": "class"},
        ]},
    ]
    subjects = [
        {"code": "19AI414", "name": "Fundamentals of Web Application Development (FWAD)"},
        {"code": "19EN612", "name": "German Basic (GER)"},
        {"code": "19PH206", "name": "Physics for Information Technology (PHY)"},
        {"code": "19CY205", "name": "Principles of Chemistry in Engineering (CHE)"},
        {"code": "19MA201", "name": "Calculus and Matrix Algebra (MAT)"},
        {"code": "19EY701", "name": "Soft Skills (SS)"},
    ]
    return render(request, "timetable/index.html", {"rows": rows, "subjects": subjects})
