from django.db.models import *
from django.db.models.functions import *
from django.utils.timezone import now
from datetime import date, timedelta
from accounts.models import CustomUser

def run():
    print("=== Running 50 ORM queries ===")

    print("1.", CustomUser.objects.filter(is_active=True).count())
    print("2.", CustomUser.objects.filter(email__iendswith="@gmail.com").count())
    print("3.", CustomUser.objects.filter(city="Almaty").count())
    print("4.", CustomUser.objects.exclude(city="Almaty").count())
    print("5.", CustomUser.objects.filter(salary__gt=500000).count())
    print("6.", CustomUser.objects.filter(department="IT", country="Kazakhstan").count())
    print("7.", CustomUser.objects.filter(birth_date__isnull=True).count())
    print("8.", CustomUser.objects.filter(first_name__istartswith="A").count())
    print("9.", CustomUser.objects.count())
    print("10.", CustomUser.objects.order_by("-date_joined")[:20].count())
    print("11.", CustomUser.objects.values_list("city", flat=True).distinct().count())
    print("12.", CustomUser.objects.filter(department="Sales").count())
    print("13.", CustomUser.objects.filter(last_login__gte=now() - timedelta(days=7)).count())
    print("14.", CustomUser.objects.filter(Q(first_name__icontains="bek") | Q(last_name__icontains="bek")).count())
    print("15.", CustomUser.objects.filter(salary__gte=300000, salary__lte=700000).count())
    print("16.", CustomUser.objects.filter(department__in=["IT","HR","Finance"]).count())
    print("17.", CustomUser.objects.values("department").annotate(count=Count("id")))
    print("18.", CustomUser.objects.values("department").annotate(count=Count("id")).order_by("-count"))
    print("19.", CustomUser.objects.values("city").annotate(count=Count("id")).order_by("-count")[:5])
    print("20.", CustomUser.objects.filter(last_login__isnull=True).count())
    print("21.", CustomUser.objects.aggregate(avg_salary=Avg("salary")))
    print("22.", CustomUser.objects.aggregate(max_salary=Max("salary"), min_salary=Min("salary")))
    print("23.", CustomUser.objects.filter(phone__contains="+7").count())
    print("24.", CustomUser.objects.annotate(full_name=Concat("first_name", Value(" "), "last_name")).count())
    print("25.", CustomUser.objects.annotate(birth_year=ExtractYear("birth_date")).order_by("birth_year").count())
    print("26.", CustomUser.objects.filter(birth_date__month=5).count())
    print("27.", CustomUser.objects.filter(role="manager", salary__gt=400000).count())
    print("28.", CustomUser.objects.filter(Q(role="employee") | Q(department="HR")).count())
    print("29.", CustomUser.objects.filter(is_active=True).values("city").annotate(count=Count("id")))
    print("30.", CustomUser.objects.order_by("date_joined")[:10].count())
    print("31.", CustomUser.objects.filter(city__istartswith="A", salary__gt=300000).count())
    print("32.", CustomUser.objects.filter(Q(department__isnull=True) | Q(department="")).count())
    print("33.", CustomUser.objects.values("country").annotate(count=Count("id"), avg_salary=Avg("salary")))
    print("34.", CustomUser.objects.filter(is_staff=True).order_by("-last_login").count())
    print("35.", CustomUser.objects.exclude(email__icontains="example.com").count())
    avg_salary = CustomUser.objects.aggregate(avg=Avg("salary"))["avg"]
    print("36.", CustomUser.objects.filter(salary__gt=avg_salary).count())
    print("37.", CustomUser.objects.values("email").annotate(count=Count("id")).filter(count__gt=1))
    print("38.", CustomUser.objects.annotate(
        salary_level=Case(
            When(salary__lt=300000, then=Value("low")),
            When(salary__lte=700000, then=Value("medium")),
            When(salary__gt=700000, then=Value("high")),
            output_field=CharField(),
        )
    ).order_by("salary_level"))
    print("39.", CustomUser.objects.filter(date_joined__year=now().year).count())
    print("40.", CustomUser.objects.values("department").annotate(total_payroll=Sum("salary")))
    print("41.", CustomUser.objects.filter(department="IT", last_login__isnull=True).count())
    print("42.", CustomUser.objects.filter(country="Kazakhstan").filter(Q(city__isnull=True) | Q(city="")).count())
    print("43.", CustomUser.objects.filter(birth_date__lt=date(1990,1,1), salary__isnull=False).count())
    print("44.", CustomUser.objects.annotate(years_since_joined=ExpressionWrapper(Now() - F("date_joined"), output_field=DurationField())))
    print("45.", CustomUser.objects.filter(department="Sales", email__iendswith="@gmail.com", salary__gt=350000).count())
    print("46.", CustomUser.objects.order_by("country","-salary"))
    print("47.", CustomUser.objects.values("role").annotate(count=Count("id")).filter(count__gt=100))
    print("48.", CustomUser.objects.filter(last_login__lt=F("date_joined")).count())
    print("49.", CustomUser.objects.annotate(
        is_senior=Case(
            When(birth_date__lt=date(1985,1,1), then=Value(True)),
            default=Value(False),
            output_field=BooleanField()
        )
    ))
    print("50.", CustomUser.objects.values("department").annotate(avg_salary=Avg("salary"), count=Count("id")).filter(count__gte=20).order_by("-avg_salary"))
