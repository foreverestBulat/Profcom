class GeneratorRequest {
    constructor(token){
        this.csrftoken = token;
    }

    addCategory(idCategory, docs){
        console.log('add');
        let data = {
            idCategory: idCategory,
            docs: docs
        }
        // console.log(data);
        GeneratorRequest.sendRequest('post', '/generator_form/add_category/', data, this.csrftoken);
    }

    deleteCategory(idCategory, docs){
        console.log('delete');
        let data = {
            idCategory: idCategory,
            docs: docs
        }
        // console.log(data)
        GeneratorRequest.sendRequest('delete', '/generator_form/delete_category/', data, this.csrftoken);
    }

    editDocuments(docs){
        console.log('edit');
        GeneratorRequest.sendRequest('post', '/generator_form/edit_documents/', docs, this.csrftoken)
    }

    static sendRequest(method, url, data, csrftoken){
        $.ajax({
            type: method,
            url: url,
            headers: {
                'X-CSRFToken': csrftoken
            },
            data: {
                'data': data,
                'csrfmiddlewaretoken': csrftoken
            }
        });
    }    
}

export default GeneratorRequest;