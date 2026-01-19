from django.shortcuts import render, get_object_or_404
from .models import Student, ClassInfo, Blog, Rasm


def home(request):
    """Bosh sahifa - Dashboard"""
    students_count = Student.objects.count()

    # ClassInfo'dan o'quvchilar sonini olish
    try:
        class_info = ClassInfo.objects.first()
        total_students = class_info.oquvchilar_soni if class_info else students_count
    except:
        total_students = students_count

    # 18 ta fan
    subjects_count = 18

    # O'rtacha foiz - 94%
    avg_percentage = 94

    # 18 ta fan ro'yxati
    subjects = [
        {"nomi": "Matematika"},
        {"nomi": "Fizika"},
        {"nomi": "Kimyo"},
        {"nomi": "Biologiya"},
        {"nomi": "Ingliz tili"},
        {"nomi": "Rus tili"},
        {"nomi": "O'zbek tili"},
        {"nomi": "Adabiyot"},
        {"nomi": "Tarix"},
        {"nomi": "Geografiya"},
        {"nomi": "Informatika"},
        {"nomi": "Jismoniy tarbiya"},
        {"nomi": "Chizmachilik"},
        {"nomi": "Musiqa"},
        {"nomi": "Texnologiya"},
        {"nomi": "Iqtisod"},
        {"nomi": "Huquq"},
        {"nomi": "Ekologiya"},
    ]

    # So'nggi bloglar
    recent_blogs = Blog.objects.all()[:3]

    context = {
        'students_count': total_students,
        'subjects_count': subjects_count,
        'avg_percentage': avg_percentage,
        'subjects': subjects,
        'recent_blogs': recent_blogs,
    }
    return render(request, 'sinf/home.html', context)


def students_list(request):
    """O'quvchilar ro'yxati"""
    students = Student.objects.all()

    # Har bir o'quvchi uchun 94% foiz
    students_data = []
    for student in students:
        students_data.append({
            'student': student,
            'avg_percentage': 94
        })

    context = {
        'students_data': students_data,
    }
    return render(request, 'sinf/students.html', context)


def student_detail(request, pk):
    """O'quvchi tafsilotlari - 18 ta fan bo'yicha 94% natijalar"""
    student = get_object_or_404(Student, pk=pk)

    # 18 ta fan va har biri uchun 94%
    subjects = [
        "Matematika", "Fizika", "Kimyo", "Biologiya",
        "Ingliz tili", "Rus tili", "O'zbek tili", "Adabiyot",
        "Tarix", "Geografiya", "Informatika", "Jismoniy tarbiya",
        "Chizmachilik", "Musiqa", "Texnologiya", "Iqtisod",
        "Huquq", "Ekologiya"
    ]

    results = []
    for subject in subjects:
        results.append({
            'subject': {'nomi': subject},
            'percentage': 94
        })

    context = {
        'student': student,
        'results': results,
    }
    return render(request, 'sinf/student_detail.html', context)


def subjects_list(request):
    """Fanlar ro'yxati - foydalanilmaydi"""
    return render(request, 'sinf/subjects.html')


def rasmlar(request):
    """Rasmlar galereyasi"""
    rasmlar = Rasm.objects.all().order_by('-created')
    context = {
        'rasmlar': rasmlar,
    }
    return render(request, 'sinf/rasmlar.html', context)


def rasm_detail(request, pk):
    """Rasm tafsilotlari"""
    rasm = get_object_or_404(Rasm, pk=pk)
    context = {
        'rasm': rasm,
    }
    return render(request, 'sinf/rasm_detail.html', context)


def blog_list(request):
    """Blog postlar ro'yxati"""
    blogs = Blog.objects.all().order_by('-yaratilgan_sana')
    context = {
        'blogs': blogs,
    }
    return render(request, 'sinf/blog_list.html', context)


def blog_detail(request, pk):
    """Blog post tafsilotlari"""
    blog = get_object_or_404(Blog, pk=pk)
    context = {
        'blog': blog,
    }
    return render(request, 'sinf/blog_detail.html', context)