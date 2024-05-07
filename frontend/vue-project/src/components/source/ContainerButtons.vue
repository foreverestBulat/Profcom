<template>
    <div class="container mt-5 ">
        <div class="row justify-content-md-center mt-5 mb-5 ">
            <div class="col-sm-5 mb-3 mb-sm-0">
                <div class="card border-2 shadow" style="border-color: #0069d9;">
                    <div class="card-body">
                        <h5 class="card-title">Материальная помощь от университета</h5>
                        <p class="card-text">Только для студентов бюджетной формы обучения.</p>

                        <div class="d-grid gap-2 col-6 mx-auto">
                            <a class="btn btn-outline-primary" style="border-color: #0069d9;" name="U" type="submit">Выбрать</a>
                        </div>
                        <!-- <form action="{% url 'choose_type' %}" method="post">
                            {% csrf_token %}
                        </form> -->
                    </div>
                </div>
            </div>
            <div class="col-sm-5">
                <div class="card border-2 shadow" style="border-color: #0069d9">
                    <div class="card-body">
                        <h5 class="card-title">Материальная помощь от профкома</h5>
                        <p class="card-text">Для всех членов Профсоюза.</p>
                        
                        <div class="d-grid gap-2 col-6 mx-auto">
                            <a class="btn btn-outline-primary d-grid gap-2" name="P" type="submit">Выбрать</a>
                        </div>
                        <!-- <form action="{% url 'choose_type' %}" method="post">
                            {% csrf_token %}
                        </form> -->
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>