from django.shortcuts import render, redirect, get_object_or_404
from .models import MediaFile
from .forms import MediaFileForm
# Create your views here.


def upload_file(request):
    if request.method == 'POST':
        form = MediaFileForm(request.POST, request.FILES)
        if (form.is_valid):
            form.save()
            return redirect('mediaapp:file_list')
    else:
        form = MediaFileForm()
    return render(request, 'mediaapp/upload.html',{"form":form})

def file_list(request):
    files = MediaFile.objects.all()
    return render(request, 'mediaapp/file_list.html', {'files': files})

def delete_file(request, pk):
    file = get_object_or_404(MediaFile, pk=pk)
    file.file.delete()  # Delete the actual file from storage
    file.delete()  # Delete the database record
    return redirect('mediaapp:file_list')
