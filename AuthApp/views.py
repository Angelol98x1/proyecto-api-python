import json
from django.shortcuts import render
from django.views import View
from AuthApp.models import Company
from django.http.response import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
# Create your views here.

class CompanyView(View):
    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)
    #metodo get
    def get(self, request, id=0):
        if id > 0:     
            companies = list(Company.objects.filter(id=id).values()) 
            if len(companies) > 0:
                company= companies[0]
                datos = {'message': "success", 'companies': company}
            else:  
                datos = {'message': "companies not found..."}
            return JsonResponse(datos)
        else:
            companies = list(Company.objects.values())
            if len(companies) > 0:
                datos = {'message': "success", 'companies': companies}
            else:  
                datos = {'message': "companies not found..."}
                return JsonResponse(datos)
            

    #metodo post
    def post(self, request):
        print(request.body)
        jd = json.loads(request.body.decode("utf-8"))
        Company.objects.create(name = jd['name'], website = jd['website'], foundation =  jd['foundation'])
        datos = {'message': "success"}
        return JsonResponse(datos)
    #metodo put
    def put(self, request, id):
        jd = json.loads(request.body)
        companies = list(Company.objects.filter(id=id).values())
        if len(companies) > 0:
            company = Company.objects.get(id=id)
            company.name = jd['name']
            company.website = jd['website']
            company.foundation = jd['foundation']
            company.save()
            datos = {'message': "success"}
        else:
            datos = {'message': "companies not found..."}
        return JsonResponse(datos)
    
    #metodo delete  
    def delete(self, request, id ):
        companies= list(Company.objects.filter(id=id).delete())
        if len(companies) > 0:
            Company.objects.filter(id=id).delete() 
            datos = {'message': "success"}
        else:
            datos = {'message': "companies not found..."}
        return JsonResponse(datos)