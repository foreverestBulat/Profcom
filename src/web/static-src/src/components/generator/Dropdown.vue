<template>
    <div>
        <div class="dropdown">
            Выберите категории
        </div>
        <button class="btn btn-primary dropdown-toggle btn-lg m-4" type="button" data-bs-toggle="dropdown" aria-expanded="false">
            Категории
        </button>
        <ul class="dropdown-menu">
            <li v-for="item in categories" :key="item.pk">
                <a v-if="!isLoading" class="dropdown-item" @click="clickHandler(item.pk)">{{ item.fields.short_name }}</a>
                <a v-else class="disabled dropdown-item" @click="clickHandler(item.pk)">{{ item.fields.short_name }}</a>
            </li>
        </ul>
    </div>
</template>

<script>
    export default {
        props: ["categories", "isLoading"],
        methods: {
            clickHandler(pk) {
                this.$emit('add-category', {
                    pk: pk,
                    method: 'addCategory'
                });
            }
        }
    }
</script>