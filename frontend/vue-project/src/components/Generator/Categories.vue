<template>
    CATEGORIES
</template>

<script>
    import {getCategoriesForGenerator} from '../../common/api.service.js'

    export default {
        data () {
            return {
                categories: []
            }
        },
        watch: {
            '$route.params.form': {
                immediate: true,
                async handler(form) {
                    console.log(form);
                    // this.categories = await getCategoriesForGenerator(form);
                }
            }
        }
    }
</script>