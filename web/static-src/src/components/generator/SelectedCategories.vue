<script setup>

</script>

<template>
    <table class="table table-hover">
            <thead>
                <tr>
                    <th scope="col">Категория</th>
                    <th scope="col">Документы</th>
                </tr>
            </thead>
            <tbody class="selectedCategories">

                <tr>
                    <td>
                        <!-- {{ category.name }} -->
                    </td>
                    <td>
                        <!-- {{ category.documents }} -->
                    </td>
                    <td>
                        <a class="btn btn-danger btn-lg align-items-middle">
                            Удалить
                        </a>
                    </td>
                </tr>
            
            </tbody>
        </table>
</template>

<script>
    export default {
        props: {
            selectedCategory: {
                type: Number,
                default: null
            }
        },
    }
</script>

<style scoped>

</style>
