<template>
    Компонент ДАнил
    <!-- <form method="post" action="http://localhost:8000/test">
        <input type="text">
        <button type="submit">SEND</button>
    </form> -->
    <form action="" @submit.prevent="post" method="post">
        
        <input v-model="name" type="text">
        <button type="submit">SEND</button>
    </form>

</template>

<script>
    import {postForm} from '../common/api.service.js';

    export default {
        data () {
            return {
                name: null
            }
        },
        methods: {
            async post() {
                console.log('post');
                console.log(this.name);
                await postForm({
                    name: this.name
                });
            }
        }
    }
</script>