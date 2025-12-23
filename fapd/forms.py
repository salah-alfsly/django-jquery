from django import forms
from . models import Account, GeneralLedger
from crispy_forms.layout import Layout, Row, Column, Submit, Field
from crispy_forms.helper import FormHelper
# class 


class AccountForm(forms.ModelForm):
    class Meta:
        model = Account
        fields = ['name', 'number', 'balance', 'description']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()

        self.helper.layout = Layout(
            Row(
                Column('name'),
            ),
            Row(
                Column('number'),
                Column('balance'),
            ),
            Row(
                Column('description'),
            ),
        )




class GeneralLedgerForm(forms.ModelForm):
    class Meta:
        model = GeneralLedger
        fields = ['debit', 'credit', 'description', 'account']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()

        self.helper.layout = Layout(
            Row(
                Column('debit'),
                Column('credit'),

            ),

            Row(
                Column('account'),
            ),
            Row(
                Column('description'),
            ),

        )










