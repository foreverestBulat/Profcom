<script setup>
    import { RouterLink, RouterView } from 'vue-router'
</script>

<template>
    <div class="col-sm-5 mb-3 mb-sm-0">
        <div class="card border-2 shadow" style="border-color: #0069d9;">
            <div class="card-body">
                <h5 class="card-title">{{ help }}</h5>
                <p class="card-text">{{ whom }}</p>

                <div class="d-grid gap-2 col-6 mx-auto">
                    <RouterLink to="source" class="btn btn-outline-primary" style="border-color: #0069d9;">
                        Выбрать
                    </RouterLink>
                </div>
                <!-- <form action="{% url 'choose_type' %}" method="post">
                    {% csrf_token %}
                </form> -->
            </div>
        </div>
    </div>
</template>

<script>
    export default {
        props: {
            help: {
                type: String,
                default: null
            },
            whom: {
                type: String,
                default: null
            }
        }
    }
</script>