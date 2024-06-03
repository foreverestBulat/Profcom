class GeneratorRequest {
    constructor(token){
        this.csrftoken = token;
    }

    async addCategory(idCategory, docs, idType){
        console.log('add');
        let data = {
            idCategory: idCategory,
            docs: docs,
            idType: idType
        }
        // console.log(data);
        await GeneratorRequest.sendRequest('post', `/generator_form/add_category/`, data, this.csrftoken);
    }

    async deleteCategory(idCategory, docs, idType){
        console.log('delete');
        let data = {
            idCategory: idCategory,
            docs: docs,
            idType: idType
        }
        // console.log(data)
        await GeneratorRequest.sendRequest('delete', `/generator_form/delete_category/`, data, this.csrftoken);
    }

    async editDocuments(docs, idType){
        console.log('edit');
        let data = {
            docs: docs,
            idType: idType
        }
        await GeneratorRequest.sendRequest('post', `/generator_form/edit_documents/`, data, this.csrftoken)
    }

    static async sendRequest(method, url, data, csrftoken){
        await $.ajax({
            type: method,
            url: url,
            headers: {
                'X-CSRFToken': csrftoken
            },
            data: {
                'data': JSON.stringify(data),
                'csrfmiddlewaretoken': csrftoken
            }
        });
    }    
}

export default GeneratorRequest;