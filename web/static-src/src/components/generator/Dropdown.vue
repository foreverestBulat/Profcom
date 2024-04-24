<script setup>
    const items = categories
</script>

<template>
    <div class="dropdown">
        Выберите категории
    </div>
    <button class="btn btn-primary dropdown-toggle btn-lg m-4" type="button" data-bs-toggle="dropdown" aria-expanded="false">
        Категории
    </button>
    <ul class="dropdown-menu">
        <li v-for="item in items" :key="item.pk">
            <a class="dropdown-item" @click="clickHandler(item.pk)">{{ item.fields.short_name }}</a>
        </li>
    </ul>
</template>

<script>
    export default {
        props: {
            selectedCategory: {
                type: Number,
                default: null
            }
        },
        methods: {
            clickHandler(pk) {
                this.$emit('update-category', {
                    pk: pk,
                    method: 'add'
                });
            }
        }
    }
</script>

<style scoped>

</style>