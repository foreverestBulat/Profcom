<script setup>
    import Dropdown from './components/generator/Dropdown.vue'
    import SeletedCategories from './components/generator/SelectedCategories.vue'
</script>

<template>
    <div class="bg-light p-5 rounded border border-primary m-4 shadow p-3 mb-5 bg-body rounded">
        <h1 class="text-center">Генерация заявления</h1>

        <Dropdown :selected-category="this.selectedCategory.pk" @update-category="updateCategory"/>

        <SeletedCategories @update-category="updateCategory"/>
    </div>
</template>

<script>
    export default {
        data () {
            return {
                selectedCategory: {
                    pk: null,
                    method: null
                }
            }
        },

        methods: {
            updateCategory(data) {
                this.selectedCategory = data;
            }
        }
    }
</script>

<style scoped>

</style>
