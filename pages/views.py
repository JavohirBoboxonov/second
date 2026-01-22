from django.shortcuts import render, redirect, get_object_or_404
from django.views import  View
from .models import Home

# Create your views here.

class HomePage(View):
    def get(self, request):
        homes = Home.objects.all()
        return render(request, 'index.html', {'homes': homes})
    
class DetailsPageView(View):
    def get(self, request, pk):
        home = Home.objects.get(id = pk)
        
        data = {
            'home': home
        }

        return render(request, 'details.html', context=data)  

class CreatePageView(View):
    def get(self, request):
        homes = Home.objects.all()
        
        data = {
            'homes': homes
        }
        return render(request, 'create_home.html', context=data)
    
    def post(self, request):
        category = request.POST.get('category'),
        where = request.POST.get('where')
        lift = request.POST.get('lift')
        parking = request.POST.get('parking')
        price = request.POST.get('price')
        desc = request.POST.get('desc')

        home = Home.objects.create(
            category = category,
            where = where,
            lift = lift,
            parking = parking,
            price = price,
            desc = desc
        )
        home.save()
        return redirect('home')

class UpdatePageView(View):
    def get(self, request, pk):
        home = get_object_or_404(Home, pk=pk)
        return render(request, 'update_home.html', {'home': home})
    
    def post(self, request, pk):
        home = get_object_or_404(Home, pk=pk)

        home.category = request.POST.get('category')
        home.where = request.POST.get('where')

        # 🔥 ASOSIY TUZATISH SHU YERDA
        home.lift = request.POST.get('lift') == 'true'
        home.parking = request.POST.get('parking') == 'true'

        home.price = request.POST.get('price')
        home.desc = request.POST.get('desc')

        home.save()
        return redirect('home')


class DeletePage(View):
    def get(self, request, pk):
        home = Home.objects.get(pk=pk)
        home.delete()
        return redirect('home') 