from django.shortcuts import render

# ตรวจสอบว่ามีฟังก์ชันเหล่านี้ครบและถูกต้อง
def index_page(request):
    return render(request, 'index.html')

def form_page(request):
    return render(request, 'form.html')

def about_page(request):
    return render(request, 'about.html')