<script setup>
    import { RouterLink } from 'vue-router'
</script>

<template>
    <li class="nav-item dropdown">
        <button class="nav-link dropdown-toggle" type="button" data-bs-toggle="dropdown" aria-expanded="false">
            Категории нуждаемости
        </button>
        <ul class="dropdown-menu show">
            <li>
                <RouterLink to="/table/budget" class="dropdown-item">Университетская помощь</RouterLink>
            </li>
            <li>
                <RouterLink to="/table/union_state" class="dropdown-item">Профсоюзная помощь</RouterLink>
            </li>
        </ul>
    </li>
</template>