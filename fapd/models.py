from django.db import models
from django.db.models import Sum
from django.core.exceptions import ValidationError
# Create your models here.

class Account(models.Model):
    name = models.CharField(max_length=100, verbose_name='اسم الحساب')
    number = models.PositiveIntegerField(verbose_name='رقم الحساب')
    balance =  models.BigIntegerField(verbose_name='الرصيد')
    description = models.TextField(verbose_name='وصف الحساب')
    created_at = models.DateTimeField(verbose_name='تاريخ الإنشاء', auto_now_add=True) 

    def delete(self, *args, **kwarge):
        has_operation = GeneralLedger.objects.filter(account = self.id).exists()

        if has_operation:
            raise ValidationError('لا يمكن حذف الحساب لوجود سجلات مرتبطه')
        return super().delete(*args, **kwarge)
    

    # def save(self, force_insert = ..., force_update = ..., using = ..., update_fields = ...):
    #     return super().save(force_insert, force_update, using, update_fields)
    
    def save(self, *args, **kwargs):

        if self.pk is not None:
            has_operation = GeneralLedger.objects.filter(account = self.id).exists()
            if has_operation:
                raise ValidationError('لا يمكن تعديل حساب يحتوي على عمليات')

        return super().save(*args, **kwargs)
 
    class Meta:
        verbose_name = 'الحساب'
    
    def __str__(self):
        return f'{self.name}'


class GeneralLedger(models.Model):
    #     📚 GeneralLedger Model (الأستاذ العام)
    # يمثل قيود اليومية أو العمليات التي تؤثر على الحسابات.
    # id → رقم تعريفي فريد للقيد.
    # date → تاريخ العملية.
    # reference_number → رقم مرجعي (مثل رقم الفاتورة أو السند).
    # description → وصف العملية (مثلاً: "سداد فاتورة كهرباء").
    # account_id → ربط بالحساب المتأثر (علاقة مع جدول Account).
    # debit → المبلغ المدين.
    # credit → المبلغ الدائن.
    # balance_after_transaction → الرصيد بعد العملية.
    # transaction_type → نوع العملية (إضافة، خصم، تحويل).
    # created_at → تاريخ إدخال القيد.
    # posted_by → المستخدم الذي أدخل العملية.
    debit = models.PositiveIntegerField(verbose_name='المبلغ المدين')
    credit = models.PositiveIntegerField(verbose_name='المبلغ الدائن')
    description = models.TextField(verbose_name='وصف العمليه')
    account = models.ForeignKey(Account, on_delete=models.PROTECT, verbose_name='الحساب')
    created_at = models.DateTimeField(verbose_name='تاريخ الإنشاء', auto_now_add=True, blank=True, null=True) 



    def update_balance_account(self, account):
        # إعادة حساب الرصيد من جميع السجلات المرتبطة بالحساب
        qs = GeneralLedger.objects.filter(account=account)
        
        # تحديث الحساب في حال وجد له سجلات 
        if qs.exists():  
            totals = qs.aggregate(
                total_debit=Sum('debit'),
                total_credit=Sum('credit')
            )
            # تحديث الرصيد
            debit_sum = totals['total_debit'] or 0
            credit_sum = totals['total_credit'] or 0
            account.balance = int(debit_sum) - int(credit_sum)
            account.save()
        else:
            # جعل الرصيد 0 في حال عدم وجود سجلات مرتبطه
            account.balance = 0
            account.save()
        

    def save(self, *args, **kwargs):
        # احفظ الحساب القديم قبل التعديل
        old_account = None
        if self.pk:  # إذا كان السطر موجود مسبقًا (تعديل وليس إضافة جديدة)
            old_account = GeneralLedger.objects.get(pk=self.pk).account

        result = super().save(*args, **kwargs) # هذه هي عملية حفظ البيانات
        
        self.update_balance_account(self.account) # حدّث الحساب الجديد
        print('new account   =   ' + str(self.account))

        # إذا تغيّر الحساب، حدّث الحساب القديم أيضًا
        if old_account and old_account != self.account:
            self.update_balance_account(old_account)
            print('old account   =   ' + str(old_account))

        return result

    def delete(self, *args, **kwargs):
        old_account = self.account

        has_later_operation = GeneralLedger.objects.filter(
            account = old_account,
            created_at__gt = self.created_at).exists()
        if has_later_operation:
            raise ValidationError("لا يمكن حذف هذه العمليه لوجود عمليه لآحقه لنفس الحساب")


        result = super().delete(*args, **kwargs)
        self.update_balance_account(old_account)
        return result


    class Meta:
        verbose_name = 'الإستاذ العام'
    
    def __str__(self):
        return f'{self.description}'
    pass