<script setup>
    import Errors from './Errors.vue';
</script>

<template>
    <div class="d-flex justify-content-around">
        <form :action="getUrl()" method="export" @submit="isAllowed($event)">
            <button :disabled="isLoading" type="submit" name="export" value="DOCX" class="btn btn-primary btn-lg m-4">Скачать WORD</button>
        </form>

        <form :action="getUrl()" method="export" @submit="isAllowed($event)">
            <button :disabled="isLoading" type="submit" name="export" value="PDF" class="btn btn-primary btn-lg m-4">Скачать PDF</button>
        </form>
    </div>
    
    <Errors :errors="errors"/>
</template>

<script>
    export default {
        props: [ 'idType', 'selectedCategories', 'selectedDocuments', 'selectDocumentsCategories', 'selectedDocumentsWithHandler', 'isLoading'],
        data () {
            return {
                errors: []
            }
        },
        methods: {
            isAllowed(event){
                items = []
                this.selectDocumentsCategories.forEach(item => {
                    if (item.length > 0) {
                        items.push(item);
                    }
                })
                if (this.selectedCategories.length > 0 && (this.selectedDocuments.length > 0 || this.selectedDocumentsWithHandler.length > 0) && items.length == 0) {
                    errors = [];
                } else {
                    event.preventDefault();
                    this.errors.push('Добавьте хотя бы одну категорию или выберите документ');
                }

            },
            getUrl(){
                return `/generator_form/export/${this.idType}`
            }
        }
    }
</script>