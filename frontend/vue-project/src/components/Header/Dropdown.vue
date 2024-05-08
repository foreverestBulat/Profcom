<script setup>
    import { RouterLink } from 'vue-router'
    // import '../../assets/bootstrap.min.css';
</script>

<template>
    <li class="nav-item dropdown">
        <!-- @click="toggleDropdown" -->
        <button class="nav-link dropdown-toggle" @click="toggleDropdown">
            Категории нуждаемости
        </button>
        <!-- class="dropdown-menu" -->
        <ul class="dropdown-menu" id="dropdown-my-script">
            <li>
                <RouterLink to="/table/budget" class="dropdown-item">Университетская помощь</RouterLink>
            </li>
            <li>
                <RouterLink to="/table/union_state" class="dropdown-item">Профсоюзная помощь</RouterLink>
            </li>
        </ul>
        <!-- <button @click="toggleClass">Нажми на меня</button> -->
        <!-- <div :class="{ active: isActive }">
            Этот блок изменит свой класс при нажатии кнопки.
        </div> -->
    </li>
</template>

<script>
    export default {
        methods: {
            toggleDropdown(){
                let ul = document.getElementById('dropdown-my-script');
                let ulClasses = ul.classList;
                if (ulClasses.length == 1){
                    ul.classList.add('show');
                } else {
                    ul.classList.remove('show');
                }
            },
        }
    }
</script>

<style>
    .dropdown-menu {
      display: none;
    }
    .dropdown-menu.show {
      display: block;
    }
</style>