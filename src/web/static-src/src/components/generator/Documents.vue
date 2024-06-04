<template>
    <h2 class="text-center">Приложение:</h2>
    <ul class="list-group m-4 selected-documents-categories">
        <li v-for="doc in selectedDocuments" class="list-group-item"> 
            <!-- this.reqDocs -->
            {{ doc.fields.name }}
        </li>
        <li v-for="doc in selectedDocumentsWithHandler" class="list-group-item d-flex justify-content-between">
            {{ doc.fields.name }}
            <a v-if="!isLoading" @click="clickHandlerDelete(doc.pk)" class="btn btn-danger align-right">Удалить</a>
            <a v-else @click="clickHandlerDelete(doc.pk)" class="disabled btn btn-danger align-right">Удалить</a>
        </li>
    </ul>

    <h2 class="text-center">Выберите документы:</h2>
    <div class="select-documents-categories">
        <ul class="list-group m-4 documents-assistance-types">
            <li v-for="doc in selectDocumentsType" :key="doc.pk" class="list-group-item align-items-center d-flex justify-content-between">
                {{ doc.fields.name }}
                <a v-if="!isLoading" @click="clickHandlerSelect(doc.pk)" class="btn btn-primary align-right">Выбрать</a>
                <a v-else @click="clickHandlerSelect(doc.pk)" class="disabled btn btn-primary align-right">Выбрать</a>
            </li>
        </ul>
        <ul v-for="group in selectDocumentsCategories" class="list-group m-4 documents-assistance-types">
            <li v-for="doc in group" class="list-group-item align-items-center d-flex justify-content-between">
                {{ doc.fields.name }}
                <a v-if="!isLoading" @click="clickHandlerSelect(doc.pk)" class="btn btn-primary align-right">Выбрать</a>
                <a v-else @click="clickHandlerSelect(doc.pk)" class="disabled btn btn-primary align-right">Выбрать</a>
            </li>
        </ul>
    </div>
</template>

<script>
    // console.log(selectDocumentsType);
    export default {
        props: ['selectedDocuments', 'selectDocumentsType', 'selectDocumentsCategories', 'selectedDocumentsWithHandler', 'isLoading'], //'groupsSelectDocuments'
        
        methods: {
            clickHandlerSelect(pk) {
                this.$emit('select-document', {
                    pk: pk,
                    method: 'selectCategory'
                });
            },
            clickHandlerDelete(pk){
                this.$emit('delete-document', {
                    pk: pk,
                    method: 'deleteDocument'
                })
            }
        }
    }
</script>