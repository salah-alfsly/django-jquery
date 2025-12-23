from django.urls import path
from . views import AccountView, AccountBaseDatatableView
from . views import GeneralLedgerView, GeneralLedgerBaseDatatableView

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('account/', AccountView.as_view(), name = 'account'),
    path('account/datatable/', AccountBaseDatatableView.as_view(), name = 'account-datatable'),

    path('generalledger/', GeneralLedgerView.as_view(), name = 'generalledger'),
    path('generalledger/datatable/', GeneralLedgerBaseDatatableView.as_view(), name = 'generalledger-datatable'),
]