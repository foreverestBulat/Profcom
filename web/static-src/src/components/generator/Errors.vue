<template>
    <div class="errors">
        <div v-for="error in errors" class="alert alert-danger">
            <ul>
                <li>
                    {{ error }}
                </li>
            </ul>
        </div>
    </div>
</template>

<script>
    export default {
        props: ['errors']
    }
</script>