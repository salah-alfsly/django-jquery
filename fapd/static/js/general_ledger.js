// $('#btn-edit-row-generalledger')

$(function(){
    // alert('تم الدخول')
    _init()
})

function _init(){
    btnEditRowGeneralLedger()
    btnSaveGeneralLedger()
    btnCloseGeneralLedgerDialog()
    btnOpenDialogFormGeneralLedger()
    btnDeleteRowGeneralLedger()
}

class Messages{
    static success(message) {
        $('#successMsg').text(String(message)).removeClass('d-none').fadeIn().delay(2000).fadeOut()
    }

    static error(message) {
        $('#errorMsg').text(String(message)).removeClass('d-none').fadeIn().delay(2000).fadeOut()
    }
}

function btnDeleteRowGeneralLedger(){
    $(document).on('click', '#btn-delete-row-generalledger', function(){
        if(confirm('هل انت متأكد نت حذف السجل')){
            id = $(this).data('id')
            data = JSON.stringify({'id': id})
            DeleteRowDataGeneralLedgerFromtoDatabase(data)
        }
    })
}

function resetFormGeneralLedger(){
    $('#container-form-generalledger form')[0].reset()
    $('#container-form-generalledger form').removeData('id');
    $('#container-form-generalledger form').removeData('operation');
}

function btnEditRowGeneralLedger(){
    $(document).on('click', '#btn-edit-row-generalledger', function(){
        id = $(this).data('id')
        
        td = $(this).closest('td')
        data = fetchRowDataGeneralLedgerFromDatatabel(td)
        setRowDataGeneralLedgerIntoForm(data, id)
        openDialogFormGeneralLedger()
    })
}

function btnSaveGeneralLedger(){
    $('#btn-save-generalledger').click(function(){
        console.log('تم النقر على الزر')
        form = $('#container-form-generalledger form')[0];
        formData = new FormData(form);
        operation = $('#container-form-generalledger form').data('operation');
        if(!operation || !operation === 'edit'){
            addRowDataGeneralLedgerIntoDatabase(formData)
        }
        else if(operation === 'edit'){
            editRowDataGeneralLedgerInDatabase(formData)
        }
    })
}


function DeleteRowDataGeneralLedgerFromtoDatabase(formData){
    ajax('../generalledger/', 'DELETE', formData)
        .then(function(data){
            reloadDatatableGeneralLedger()
        })
}


function editRowDataGeneralLedgerInDatabase(formData){
    id = $('#container-form-generalledger form').data('id')
    formData.append('id', id)
    // تحويله إلى كائن عادي
    const dataObj = Object.fromEntries(formData);
    // تحويله إلى JSON
    const jsonData = JSON.stringify(dataObj);
    ajax('../generalledger/', 'PUT', jsonData)
        .then(function(data){
            reloadDatatableGeneralLedger()
            closeDialogFormGeneralLedger()
            resetFormGeneralLedger()
        })
}


function addRowDataGeneralLedgerIntoDatabase(formData){
    ajax('../generalledger/', 'POST', formData)
        .then(function(data){
            reloadDatatableGeneralLedger()
            closeDialogFormGeneralLedger()
            resetFormGeneralLedger()
        })
}

function reloadDatatableGeneralLedger(){
    $('#generalledger-datatable').DataTable().ajax.reload(null, false);
}


function fetchRowDataGeneralLedgerFromDatatabel(td){
    if (td.hasClass('child')){
        td.prev();
    }
    data = $('#generalledger-datatable').DataTable().row(td).data()
    delete data.action;
    console.log(data);
    return data
}

function setRowDataGeneralLedgerIntoForm(data, id){
    $('#id_debit').val(data.debit)
    $('#id_credit').val(data.credit)
    $('#id_account option').filter(function(){
        return $.trim($(this).text()) == data.account
    }).prop('selected', true)

    // $("#id_account option").filter(function() {
    // return $.trim($(this).text()) === data.account;
    // }).prop("selected", true);



    $('#id_description').val(data.description)
    $('#container-form-generalledger form').data('id', id)
    $('#container-form-generalledger form').data('operation', 'edit')
}

function btnCloseGeneralLedgerDialog(){
    $('#btn-close-generalledger-dialog').click(function(){
        closeDialogFormGeneralLedger()
        resetFormGeneralLedger()
    })
}

function btnOpenDialogFormGeneralLedger(){
    $('#btn-open-add-row-generalledger').click(function(){
         openDialogFormGeneralLedger() 
    })
}

function openDialogFormGeneralLedger(){
    $('#generalledger-form-dialgo').modal('show')
}

function closeDialogFormGeneralLedger(){
    $('#generalledger-form-dialgo').modal('hide')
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
