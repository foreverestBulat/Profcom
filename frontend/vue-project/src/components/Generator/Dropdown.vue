<template>
    <div class="dropdown">
        sadads
        <button class="btn btn-primary dropdown-toggle btn-lg m-4" type="button" data-bs-toggle="dropdown" aria-expanded="false">
            Категории
        </button>
        <ul class="dropdown-menu">
            <li>
                здесь будут категории
                <!-- <a class="dropdown-item" onClick="addCategory('{{ category.name }}', '{{ category.documents }}',{{ category.id }})">{{ category.short_name }}</a> -->
            </li>
        </ul>
    </div>
</template>

<script>
    // import 

    export default {
        data () {
            return {
                categories: []
            }
        },
        mounted (){
            this.categories = []
        },

        methods: {

        }
    }
</script>