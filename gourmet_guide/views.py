from django.shortcuts import render
from django.views import generic
from gourmet_guide.models import Category, Shop
from django.urls import reverse_lazy
import requests
import urllib

makeUrl = "https://msearch.gsi.go.jp/address-search/AddressSearch?q="

s_quote = urllib.parse.quote('千葉県南房総市富浦町青木123-1')

response = requests.get(makeUrl + s_quote)

print(response.json()[0]["geometry"]["coordinates"])



class IndexView(generic.ListView):
    model = Shop

    
class DetailView(generic.DetailView):
    template_name = 'gourmet_guide/wonderful_shop_detail.html'
    model = Shop

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        shop_instance = self.get_object()
        address = shop_instance.address

        makeUrl = "https://msearch.gsi.go.jp/address-search/AddressSearch?q="
        
        s_quote = urllib.parse.quote(address)
        
        response = requests.get(makeUrl + s_quote)
        print("response", response)
        print("response_text",response.text)

        coordinates = response.json()[0]["geometry"]["coordinates"]

        print("coordinates", coordinates)
        reversed_coordinates = reversed(coordinates)
        context['coordinates'] = ",".join(map(str, reversed_coordinates))

        print("context['coordinates']", context['coordinates'])


        return context
    


class CreateView(generic.edit.CreateView):
    model = Shop
    fields = "__all__"

class UpdateView(generic.edit.UpdateView):
    model = Shop
    fields = "__all__"
    
class DeleteView(generic.edit.DeleteView):
    model = Shop
    success_url = reverse_lazy('gourmet_guide:index')