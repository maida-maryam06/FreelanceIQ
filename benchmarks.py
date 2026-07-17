# Approximate Pakistani freelance market hourly rate ranges (PKR), by skill and
# experience level. Used for the "Market Comparison" feature. These are
# reference midpoints compiled from publicly reported freelance platform
# averages for the Pakistani market — intended as a rough benchmark, not a
# guarantee.

SKILL_CATEGORIES = [
    "Web Development",
    "Mobile App Development",
    "Graphic Design",
    "Content Writing",
    "Digital Marketing",
    "Video Editing",
    "Data Entry / VA",
    "AI / ML Engineering",
]

EXPERIENCE_LEVELS = ["Beginner (0-1 yrs)", "Intermediate (1-3 yrs)", "Expert (3+ yrs)"]

# (low_pkr_per_hour, high_pkr_per_hour)
MARKET_RATES_PKR = {
    "Web Development": {
        "Beginner (0-1 yrs)": (600, 1200),
        "Intermediate (1-3 yrs)": (1200, 2500),
        "Expert (3+ yrs)": (2500, 5500),
    },
    "Mobile App Development": {
        "Beginner (0-1 yrs)": (700, 1300),
        "Intermediate (1-3 yrs)": (1300, 2800),
        "Expert (3+ yrs)": (2800, 6000),
    },
    "Graphic Design": {
        "Beginner (0-1 yrs)": (400, 900),
        "Intermediate (1-3 yrs)": (900, 1800),
        "Expert (3+ yrs)": (1800, 3800),
    },
    "Content Writing": {
        "Beginner (0-1 yrs)": (350, 800),
        "Intermediate (1-3 yrs)": (800, 1600),
        "Expert (3+ yrs)": (1600, 3200),
    },
    "Digital Marketing": {
        "Beginner (0-1 yrs)": (500, 1000),
        "Intermediate (1-3 yrs)": (1000, 2200),
        "Expert (3+ yrs)": (2200, 4500),
    },
    "Video Editing": {
        "Beginner (0-1 yrs)": (450, 950),
        "Intermediate (1-3 yrs)": (950, 2000),
        "Expert (3+ yrs)": (2000, 4200),
    },
    "Data Entry / VA": {
        "Beginner (0-1 yrs)": (300, 600),
        "Intermediate (1-3 yrs)": (600, 1100),
        "Expert (3+ yrs)": (1100, 2000),
    },
    "AI / ML Engineering": {
        "Beginner (0-1 yrs)": (900, 1800),
        "Intermediate (1-3 yrs)": (1800, 3800),
        "Expert (3+ yrs)": (3800, 8000),
    },
}


def get_benchmark(skill_category, experience_level):
    return MARKET_RATES_PKR.get(skill_category, {}).get(experience_level)


def compare_to_market(hourly_rate_pkr, skill_category, experience_level):
    band = get_benchmark(skill_category, experience_level)
    if not band:
        return {"status": "unknown", "low": None, "high": None}

    low, high = band
    if hourly_rate_pkr < low:
        status = "below_market"
    elif hourly_rate_pkr > high:
        status = "above_market"
    else:
        status = "within_market"

    return {"status": status, "low": low, "high": high}
