<template>
    <table class="table table-hover">
        <thead>
            <tr>
                <th scope="col">Категория</th>
                <th scope="col">Документы</th>
            </tr>
        </thead>
        <tbody class="selectedCategories">
            <tr v-for="category in categories">
                <td>
                    {{ category.fields.name }}
                </td>
                <td>
                    {{ category.fields.documents }}
                </td>
                <td>
                    <a class="btn btn-danger btn-lg align-items-middle" @click="removeCategory(category.pk)">
                        Удалить
                    </a>
                </td>
            </tr>
        </tbody>
    </table>
</template>

<script>
    export default {
        props: ["categories"],
        methods: {
            removeCategory(pk) {
                this.$emit('delete-category', {
                    pk: pk,
                    method: 'deleteCategory'
                });
            }
        }
    }
</script>