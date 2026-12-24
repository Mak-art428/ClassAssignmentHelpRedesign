from django.shortcuts import render, redirect
from .forms import EnquiryForm


def contact(request):
    if request.method == 'POST':
        form = EnquiryForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('enquiry_success')
    else:
        form = EnquiryForm()

    return render(request, 'contact/contact.html', {
        'form': form
    })


def enquiry_success(request):
    return render(request, 'contact/enquiry_success.html')