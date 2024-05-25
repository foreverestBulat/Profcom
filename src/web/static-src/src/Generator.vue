<script setup>
    import Dropdown from './components/generator/Dropdown.vue';
    import SelectedCategories from './components/generator/SelectedCategories.vue';
    import Documents from './components/generator/Documents.vue';
    import Buttons from './components/generator/Buttons.vue';
    import GeneratorRequest from './components/generator/services/ajaxrequests.js';
</script>

<template>
    <div class="bg-light p-5 rounded border border-primary m-4 shadow p-3 mb-5 bg-body rounded">
        <h1 class="text-center">Генерация заявления</h1>
        <Dropdown 
            :categories="categories" 
            @add-category="addCategory"/> 
        <SelectedCategories 
            :categories="selectedCategories" 
            @delete-category="deleteCategory"/>
        <Documents 
            :selectedDocuments="selectedDocuments" 
            :selectDocumentsType="selectDocumentsType" 
            :selectDocumentsCategories="selectDocumentsCategories"
            :selectedDocumentsWithHandler="selectedDocumentsWithHandler"
            @select-document="selectDocument" 
            @delete-document="deleteDocument"/>
        <Buttons 
            :selectedCategories="selectedCategories" 
            :selectedDocuments="selectedDocuments" 
            :selectDocumentsCategories="selectDocumentsCategories"
            :selectedDocumentsWithHandler="selectedDocumentsWithHandler"
            :selectDocumentsTypeDefault="selectDocumentsTypeDefault"/>
    </div>
</template>

<script>
    export default {
        data () {
            return {
                allDocuments: allDocuments,
                categoriesDocuments: categoriesDocuments,
                categories: categories,
                selectedCategories: [],
                selectedDocuments: requiredDocuments,
                selectedDocumentsWithHandler: [],
                selectDocumentsTypeDefault: selectDocumentsType,
                selectDocumentsType: selectDocumentsType,
                selectDocumentsCategories: [],
                request: new GeneratorRequest(csrftoken)
            };
        },
        mounted() {
            // console.log(this.selectedDocuments);
            // console.log(this.selectDocumentsTypeDefault);
            // console.log('asdasdasd_--------------------');
            this.selectedCategories = savingCategories;
            let pks = this.categoriesDocuments.filter((item) => savingCategories.map(item => item.pk).includes(item.fields.category)).map(item => item.fields.document);
            let addDocuments = this.allDocuments.filter((doc) => pks.includes(doc.pk));

            if (addDocuments){
                let groupSelectDocuments = [];
                addDocuments.forEach(element => {
                    if (!(this.selectedDocuments.some((item) => item.pk === element.pk))){
                        if (element.fields.is_choice){
                            groupSelectDocuments.push(element);
                        } else {
                            this.selectedDocuments.push(element);
                        }
                    }
                });

                if (groupSelectDocuments.length > 0){
                    this.selectDocumentsCategories.push(groupSelectDocuments);
                }
            }
        },
        methods: {
            addCategory(value) {
                if (this.selectedCategories.some((item) => item.pk === value.pk)){ return; }

                let category = this.categories.find((category) => category.pk === value.pk);
                let pks = this.categoriesDocuments.filter((el) => el.fields.category === value.pk).map(item => item.fields.document);
                let addDocuments = this.allDocuments.filter((doc) => pks.includes(doc.pk));

                if (category){
                    this.selectedCategories.push(category);
                }
                // docs = [];
                if (addDocuments){
                    let groupSelectDocuments = [];
                    addDocuments.forEach(element => {
                        if (!(this.selectedDocuments.some((item) => item.pk === element.pk))){
                            if (element.fields.is_choice){
                                groupSelectDocuments.push(element);
                                // docs.push(element.pk);
                            } else {
                                this.selectedDocuments.push(element);
                            }
                        }
                    });

                    if (groupSelectDocuments.length > 0){
                        this.selectDocumentsCategories.push(groupSelectDocuments);
                    }
                }
                // console.log(this.selectedDocuments.concat(this.selectedDocumentsWithHandler));
                this.request.addCategory(value.pk, this.selectedDocuments.concat(this.selectedDocumentsWithHandler).map(item => item.pk));
            },
            deleteCategory(value){
                this.selectedCategories = this.selectedCategories.filter(category => category.pk !== value.pk)
                let pks = this.categoriesDocuments.filter((item) => item.fields.category == value.pk).map(item => item.fields.document);
                this.selectedDocuments = this.selectedDocuments.filter((item) => !pks.includes(item.pk));
                
                let category = categories.find((category) => category.pk == value.pk);
                let pks2 = categoriesDocuments.filter((el) => el.fields.category == value.pk).map(item => item.fields.document);
                let deleteDocuments = allDocuments.filter((doc) => pks.includes(doc.pk));
                
                for (let index = 0; index < this.selectDocumentsCategories.length; index++) {
                    group = this.selectDocumentsCategories[index];                    
                    if (group.filter((item) => pks2.includes(item.pk)).length > 0){
                        this.selectDocumentsCategories = this.selectDocumentsCategories.filter((group, index2) => index2 !== index);
                        break;
                    }
                }

                this.selectedDocumentsWithHandler = this.selectedDocumentsWithHandler.filter((item) => !pks2.includes(item.pk));
                this.request.deleteCategory(value.pk, this.selectedDocuments.concat(this.selectedDocumentsWithHandler).map(item => item.pk));
            },
            selectDocument(value){
                let document = allDocuments.find((item) => item.pk === value.pk);

                if (this.selectDocumentsType.map(item => item.pk).includes(value.pk)){
                    if (!this.selectedDocumentsWithHandler.map(item => item.pk).includes(value.pk)){
                        this.selectedDocumentsWithHandler.push(document);
                        this.selectDocumentsType = [];
                    }
                } else {
                    if (!this.selectedDocumentsWithHandler.map(item => item.pk).includes(value.pk)){
                        for (let index = 0; index < this.selectDocumentsCategories.length; index++){
                            group = this.selectDocumentsCategories[index];
                            if (group.map(item => item.pk).includes(value.pk))
                            {   
                                this.selectedDocumentsWithHandler.push(document);
                                this.selectDocumentsCategories[index] = [];
                            }
                        }
                    }
                }
                this.request.editDocuments(this.selectedDocuments.concat(this.selectedDocumentsWithHandler).map(item => item.pk));
            },
            deleteDocument(value) {
                let document = allDocuments.find((item) => item.pk === value.pk);
                this.selectedDocumentsWithHandler = this.selectedDocumentsWithHandler.filter((item) => item.pk !== value.pk);

                this.selectDocumentsCategories = this.selectDocumentsCategories.filter((item) => item.length > 0);
                if (this.selectDocumentsTypeDefault.map(item => item.pk).includes(value.pk)){
                    this.selectDocumentsType = this.selectDocumentsTypeDefault;
                    return;
                }             
                
                let category = this.categoriesDocuments.find((item) => item.fields.document === value.pk).fields.category;
                let pks = categoriesDocuments.filter((el) => el.fields.category === category).map(item => item.fields.document);
                let addDocuments = allDocuments.filter((doc) => pks.includes(doc.pk));

                if (addDocuments){
                    let groupSelectDocuments = [];
                    addDocuments.forEach(element => {
                        if (!(this.selectedDocuments.some((item) => item.pk === element.pk))){
                            if (element.fields.is_choice){
                                groupSelectDocuments.push(element);
                            } else {
                                this.selectedDocuments.push(element);
                            }
                        }
                    });

                    if (groupSelectDocuments.length > 0){
                        this.selectDocumentsCategories.push(groupSelectDocuments);
                    }
                }
                this.request.editDocuments(this.selectedDocuments.concat(this.selectedDocumentsWithHandler).map(item => item.pk));
            }
        },
    }
</script>