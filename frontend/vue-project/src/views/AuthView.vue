<script setup>
    import { RouterLink, RouterView } from 'vue-router'
</script>

<template>
    <div class="container py-5">
        <div class="d-flex justify-content-md-center align-items-center container ">
            <div class="row justify-content-md-center mt-5 mb-5 ">
                <div class="card text-center border-2 shadow" style="border-color: #0069d9;">
                    <div class="card-header">
                        <img src="../assets/images/kfu.png"  alt="Logo" width="150" height="60" class="d-inline-block align-text-center">
                        <h4 style="color: #0069d9">
                            Профком
                        </h4>
                    </div>
                  <div class="card-body items-align-center">
                      <form action="" method="post">
                        <div class="form-group card-title mt-4" style="text-align:center">
                            <h3>Вход в личный кабинет</h3>
                        </div>
  
                        <div class="form-group mt-5">
                            <div class="row">
                                <div class="d-grid gap-2 col-11 mx-auto">
                                    <RouterLink to="/source" class="btn btn-primary btn-lg">Перейти на главную</RouterLink>
                                </div>
                            </div>
                        </div>
                        <div class="text-center">
                            <a :href="unienvUrl" class="btn btn-outline-primary mt-1 btn-lg d-grid gap-2 col-11 mx-auto">
                                Войти через аккаунт КФУ
                            </a>
                        </div>
                    </form>
                  </div>
    
                </div>
            </div>
        </div>
    </div>
</template>

<script>
    import { getUnienvUrl } from '../common/api.service.js';
    export default {
        data () {
            return {
                unienvUrl: null
            }
        },
        async mounted() {
            this.unienvUrl = await getUnienvUrl();
            // console.log(this.unienvUrl);
            // console.log(this.unienvUrl);
        }
    }
</script>