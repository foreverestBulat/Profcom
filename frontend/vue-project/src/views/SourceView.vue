<script setup>
    import TheWelcome from '../components/source/TheWelcome.vue';
    import Button from '../components/source/Button.vue';
</script>

<template>
    <center>
        <TheWelcome />
        <div class="container mt-5 ">
            <div class="row justify-content-md-center mt-5 mb-5 ">
                <Button 
                    help="Материальная помощь от университета"
                    whom="Только для студентов бюджетной формы обучения." />
                <Button 
                    help="Материальная помощь от профкома"
                    whom="Для всех членов Профсоюза." />
            </div>
        </div>
    </center>
</template>