class GeneratorRequest {
    constructor(token){
        this.csrftoken = token;
    }

    async addCategory(idCategory, docs){
        console.log('add');
        let data = {
            idCategory: idCategory,
            docs: docs
        }
        // console.log(data);
        await GeneratorRequest.sendRequest('post', '/generator_form/add_category/', data, this.csrftoken);
    }

    async deleteCategory(idCategory, docs){
        console.log('delete');
        let data = {
            idCategory: idCategory,
            docs: docs
        }
        // console.log(data)
        await GeneratorRequest.sendRequest('delete', '/generator_form/delete_category/', data, this.csrftoken);
    }

    async editDocuments(docs){
        console.log('edit');
        await GeneratorRequest.sendRequest('post', '/generator_form/edit_documents/', docs, this.csrftoken)
    }

    static async sendRequest(method, url, data, csrftoken){
        await $.ajax({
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