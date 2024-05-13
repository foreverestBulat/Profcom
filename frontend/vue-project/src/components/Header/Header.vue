<script setup>
    import { RouterLink, RouterView } from 'vue-router'
    import Dropdown from './Dropdown.vue';
</script>

<template>
    <nav class="navbar navbar-expand-lg bg-body-tertiary shadow">
        <div class="container-fluid">
            <RouterLink to="/source" class="navbar-brand" style="color: #0069d9" href="#">
                <img src="../../assets/images/kfu.png" alt="Logo" width="100" height="40" class="d-inline-block align-text-center">
                Профком
            </RouterLink>
            <div class="collapse navbar-collapse" id="navbarSupportedContent">
                <ul class="navbar-nav me-auto mb-2 mb-lg-0 nav-underline fw-medium">
                    <li class="nav-item">
                        <RouterLink to="/source" class="nav-link" aria-current="page">Главная</RouterLink>
                    </li>

                    <Dropdown />
                    
                </ul>
                <div class="d-flex nav-underline">
                    <RouterLink to="/auth" class="nav-link me-2 fw-medium">Вход</RouterLink>
                </div>
            </div>
        </div>
    </nav>
</template>