import json
from typing import Any, Dict, Type
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
import pdb
from django.db.models import Q
from django.core.exceptions import ValidationError
from django.db import models

# Create your views here.

class ShowMessageToUser:
    STATUS_SUCCESS: Dict[str, Any] = {'status': 'success'}
    STATUS_ERROR: Dict[str, Any] = {'status': 'error'}

    @staticmethod
    def message(message: str)-> Dict[str, Any]:
        return {'message' : message}


class CRUD():
    
    @staticmethod
    def post(request, form_class ,*args, **kwargs):
        form = form_class(request.POST)
        if form.is_valid():
            form.save()

            return JsonResponse({
                **ShowMessageToUser.STATUS_SUCCESS, 
                **ShowMessageToUser.message('تم إدخال البيانات بنجاح')
                })
        
        return JsonResponse({
            **ShowMessageToUser.STATUS_ERROR, 
            **ShowMessageToUser.message('خطأ في عملية إدخال البيانات')
            })


    @staticmethod
    def put( request, model_class : Type[models.Model], form_class , *args, **kwargs):
        data = json.loads(request.body)
        print('request     ' + str(data))

        if data.get('id'):
            instance = get_object_or_404(model_class, id = int(data.get('id')))
            try:
                form = form_class(data, instance = instance)

                if form.is_valid():
                    form.save()

                    return JsonResponse({
                        **ShowMessageToUser.STATUS_SUCCESS, 
                        **ShowMessageToUser.message('تم تعديل البيانات بنجاح')
                        })
                
                return JsonResponse({
                    **ShowMessageToUser.STATUS_ERROR, 
                    **ShowMessageToUser.message('خطأ في عملية تعديل البيانات')
                    })
            
            except ValidationError as e:
                return JsonResponse({
                    **ShowMessageToUser.STATUS_ERROR, 
                    **ShowMessageToUser.message(e.message)
                    })
            
        return JsonResponse({
            **ShowMessageToUser.STATUS_ERROR, 
            **ShowMessageToUser.message(' لم يتم إستلام المعرف او ان العمليه ليست تعديل')
            })

    @staticmethod
    def delete(request, model_class , *args, **kwargs):
        try:
            data = json.loads(request.body)

            if data.get('id'):
                instance = get_object_or_404(model_class, pk=data.get('id'))
                deleted_count, _ = instance.delete()

                if deleted_count > 0:
                    return JsonResponse({
                        **ShowMessageToUser.STATUS_SUCCESS, 
                        **ShowMessageToUser.message('تم حذف البيانات بنجاح')
                        })
                
                return JsonResponse({
                    **ShowMessageToUser.STATUS_ERROR, 
                    **ShowMessageToUser.message('خطأ في عملية حذف البيانات')
                    })
            
            return JsonResponse({
                **ShowMessageToUser.STATUS_ERROR, 
                **ShowMessageToUser.message(' لم يتم إستلام المعرف او ان العمليه ليست حذف')
                })
        
        except ValidationError as e:
            return JsonResponse({
                **ShowMessageToUser.STATUS_ERROR, 
                **ShowMessageToUser.message(e.message)
                })
