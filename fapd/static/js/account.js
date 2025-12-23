// $('#btn-edit-row-account')

$(function(){
    // alert('تم الدخول')
    _init()
})

function _init(){
    btnEditRowAccount()
    btnSaveAccount()
    btnCloseAccountDialog()
    btnOpenDialogFormAccount()
    btnDeleteRowAccount()
}

class Messages{
    static success(message) {
        $('#successMsg').text(String(message)).removeClass('d-none').fadeIn().delay(2000).fadeOut()
    }

    static error(message) {
        $('#errorMsg').text(String(message)).removeClass('d-none').fadeIn().delay(2000).fadeOut()
    }
}

function btnDeleteRowAccount(){
    $(document).on('click', '#btn-delete-row-account', function(){
        if(confirm('هل انت متأكد نت حذف السجل')){
            id = $(this).data('id')
            data = JSON.stringify({'id': id})
            DeleteRowDataAccountFromtoDatabase(data)
        }
    })
}

function resetFormAccount(){
    $('#container-form-account form')[0].reset()
    $('#container-form-account form').removeData('id');
    $('#container-form-account form').removeData('operation');
}

function btnEditRowAccount(){
    $(document).on('click', '#btn-edit-row-account', function(){
        id = $(this).data('id')
        
        td = $(this).closest('td')
        data = fetchRowDataAccountFromDatatabel(td)
        setRowDataAccountIntoForm(data, id)
        openDialogFormAccount()
    })
}

function btnSaveAccount(){
    $('#btn-save-account').click(function(){
        console.log('تم النقر على الزر')
        form = $('#container-form-account form')[0];
        formData = new FormData(form);
        operation = $('#container-form-account form').data('operation');
        if(!operation || !operation === 'edit'){
            addRowDataAccountIntoDatabase(formData)
        }
        else if(operation === 'edit'){
            editRowDataAccountInDatabase(formData)
        }
    })
}


function DeleteRowDataAccountFromtoDatabase(formData){
    ajax('../account/', 'DELETE', formData)
        .then(function(data){
            reloadDatatableAccount()
        })
}


function editRowDataAccountInDatabase(formData){
    id = $('#container-form-account form').data('id')
    formData.append('id', id)
    // تحويله إلى كائن عادي
    const dataObj = Object.fromEntries(formData);
    // تحويله إلى JSON
    const jsonData = JSON.stringify(dataObj);
    ajax('../account/', 'PUT', jsonData)
        .then(function(data){
            reloadDatatableAccount()
            closeDialogFormAccount()
            resetFormAccount()
        })
}


function addRowDataAccountIntoDatabase(formData){
    ajax('../account/', 'POST', formData)
        .then(function(data){
            reloadDatatableAccount()
            closeDialogFormAccount()
            resetFormAccount()
        })
}

function reloadDatatableAccount(){
    $('#account-datatable').DataTable().ajax.reload(null, false);
}


function fetchRowDataAccountFromDatatabel(td){
    if (td.hasClass('child')){
        td.prev();
    }
    data = $('#account-datatable').DataTable().row(td).data()
    delete data.action;
    console.log(data);
    return data
}

function setRowDataAccountIntoForm(data, id){
    $('#id_name').val(data.name)
    $('#id_balance').val(data.balance)
    $('#id_number').val(data.number)
    $('#id_description').val(data.description)
    $('#container-form-account form').data('id', id)
    $('#container-form-account form').data('operation', 'edit')
}

function btnCloseAccountDialog(){
    $('#btn-close-account-dialog').click(function(){
        closeDialogFormAccount()
        resetFormAccount()
    })
}

function btnOpenDialogFormAccount(){
    $('#btn-open-add-row-account').click(function(){
         openDialogFormAccount() 
    })
}

function openDialogFormAccount(){
    $('#account-form-dialgo').modal('show')
}

function closeDialogFormAccount(){
    $('#account-form-dialgo').modal('hide')
}

function ajax(url, type = 'GET', data = null){
    return $.ajax({
        url: url,
        type: type,
        data: data,
        processData: false, 
        contentType: false, 





        success: function(data){
            console.log(data)
            if (data.status && data.message){
                if(data.status == 'success'){
                     Messages.success(data.message)
                }
                else if (data.status == 'error'){
                    Messages.error(data.message)
                }
            }
           else{
            Messages.error('لا توجد رسالة تأكيد او ان العمليه غير معروفه')
           }
        },








        
        error: function(xhr, status, error){
            Messages.error('حذت خطأ غير متوقع')
        },
    })
}



    // var formData = new FormData(this); // أخذ الفورم بالكامل
