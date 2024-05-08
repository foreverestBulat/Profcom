<template>
    <h1 class="mt-5 text-center">{{ name }}</h1>
    <table class="table table-hover mt-5">
        <thead>
            <tr class="table-primary">
                <th>
                    <div>
                        Категории
                    </div>
                </th>
                <th>
                    <div>
                        Подтверждающие документы
                    </div>
                </th>
            </tr>
        </thead>
        <tbody class="table-group-divider" style="border-top-color:#0069d9">

            <!-- {% for category in categories%} -->
            <tr v-for="category in categories">
                <td>
                    {{ category.name }}
                    <!-- {{ category.name }} -->
                </td>
                <td>
                    {{ category.documents }}
                    <!-- {{ category.documents }} -->
                </td>
            </tr>
            <!-- {% endfor %} -->

        </tbody>
    </table>
</template>

<script>
    export default {
        props: {
            name: {
                type: String,
                default: null
            },
            categories: {
                type: Array,
                default: []
            }
        }
    }
</script>