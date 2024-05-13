<script setup>
    import Table from '../components/table/Table.vue';
</script>

<template>
    <div class="container">
        <div class="table-need">
            <Table :name="table" :categories="categories"/>
        </div>
    </div>
</template>

<script>
    import { getCategories } from '../common/api.service.js';

    export default {
        data () {
            return {
                table: '',
                categories: []
            }
        },
        watch: {
            '$route.params.table': {
                immediate: true,
                async handler(newTable, oldTable) {
                    if (newTable === 'budget'){
                        this.table = 'Бюджетники';
                    } else {
                        this.table = 'Члены профсоюза'
                    }
                    this.categories = await getCategories(newTable);
                }
            }
        }
    }
</script>