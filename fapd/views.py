import json
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.generic import View, CreateView
from .models import Account, GeneralLedger
from .forms import AccountForm, GeneralLedgerForm
from django_datatables_view.base_datatable_view import BaseDatatableView
import pdb
from django.db.models import Q
from . views_helper import CRUD

# Create your views here.


class AccountView(View):

    def get(self, request, *args, **kwargs):
        form = AccountForm()
        return render(request, 'fapd/account.html', {'form': form})
    
    def post(self, request, *args, **kwargs):
        result = CRUD.post(request = request, form_class = AccountForm)
        return result
    
    def put(self, request, *args, **kwargs):
        result = CRUD.put(request=request, 
                          model_class=Account, 
                          form_class=AccountForm
                          )
        return result 
    
    def delete(self, request, *args, **kwargs):
        result = CRUD.delete(request=request, model_class=Account)
        return result
    

class GeneralLedgerView(View):

    def get(self, request, *args, **kwargs):
        form = GeneralLedgerForm()
        return render(request, 'fapd/general_ledger.html', {'form': form})
    
    def post(self, request, *args, **kwargs):
        # pdb.set_trace()
        result =  CRUD.post(request=request, form_class=GeneralLedgerForm)
        return result
    
    def put(self, request, *args, **kwargs):

        result =  CRUD.put(request=request, 
                           model_class=GeneralLedger, 
                           form_class=GeneralLedgerForm)
        return result

    def delete(self, request, *args, **kwargs):

        result = CRUD.delete(request=request, model_class=GeneralLedger)
        return result
    

class GeneralLedgerBaseDatatableView(BaseDatatableView):
    model = GeneralLedger
    columns = ['debit', 'credit', 'account', 'description', 'action']

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(( Q(debit__icontains=search) | 
                            Q(account__name__icontains=search) | 
                            Q(description__icontains=search) ) | 
                            Q(credit__icontains=search)
                            )

        return qs

    def render_column(self, row, column):
        if column == 'action':
            return f"""
                <div>
                    <button type="button" class="btn btn-primary" id="btn-edit-row-generalledger" data-id="{row.id}">تعديل</button>
                    <button type="button" class="btn btn-danger" id="btn-delete-row-generalledger" data-id="{row.id}">حذف</button>
                </div>
                """
        return super().render_column(row, column)
    

class AccountBaseDatatableView(BaseDatatableView):
    model = Account
    columns = ['name', 'number', 'balance', 'description', 'action']

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)
        
        if search:
            qs = qs.filter(( Q(name__icontains=search) | 
                            Q(description__icontains=search) ) | 
                            Q(balance__icontains=search)
                            )

            qs = qs.filter(Q(name__icontains=search))
        return qs

    def render_column(self, row, column):
        if column == 'action':
            return f"""
                <div>
                    <button type="button" class="btn btn-primary" id="btn-edit-row-account" data-id="{row.id}">تعديل</button>
                    <button type="button" class="btn btn-danger" id="btn-delete-row-account" data-id="{row.id}">حذف</button>
                </div>
                """
        return super().render_column(row, column)
    


