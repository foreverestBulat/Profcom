<template>
    <table class="table table-hover mt-5">
        <thead>
            <tr class="table-primary">
                <th>
                    <div>
                        Категории
                    </div>
                </th>
                <th>
                    <div>
                        Подтверждающие документы
                    </div>
                </th>
            </tr>
        </thead>
        <tbody class="table-group-divider" style="border-top-color:#0069d9">

            <!-- {% for category in categories%} -->
            <tr>
                <td>
                    <!-- {{ category.name }} -->
                </td>
                <td>
                    <!-- {{ category.documents }} -->
                </td>
            </tr>
            <!-- {% endfor %} -->

        </tbody>
    </table>
</template>