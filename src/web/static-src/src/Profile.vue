<script setup>

</script>

<template>
  ffffff
  <table class="table table-hover table-bordered mt-5">
      <tbody class="table-group-divider" style="border-top-color:#0069d9">
      fffffffffffffffffffffffffff
      {{primaryData}}
<!--          <tr v-for="i in primary_data" class="">-->
<!--            <th scope="row">ФИО</th>-->
<!--              <td>-->
<!--                &lt;!&ndash; this.reqDocs &ndash;&gt;-->
<!--                {{ i.fields}}-->
<!--              </td>-->
<!--          </tr>-->
<!--          <tr>-->
<!--              <th scope="row">ФИО</th>-->
<!--              <td>-->
<!--                  {{ personaldata.surname }} {{ personaldata.name }} {{ personaldata.middle_name }}-->
<!--              </td>-->
<!--          </tr>-->
<!--          <tr>-->
<!--              <th scope="row">Институт</th>-->
<!--              <td>-->
<!--                  ИТИС-->
<!--              </td>-->
<!--          </tr>-->
<!--          <tr>-->
<!--              <th scope="row">Курс</th>-->
<!--              <td>-->
<!--                  {{ personaldata.cours }}-->
<!--              </td>-->
<!--          </tr>-->
<!--          <tr>-->
<!--              <th scope="row">Группа</th>-->
<!--              <td>-->
<!--                  {{ personaldata.group_number }}-->
<!--              </td>-->
<!--          </tr>-->
      </tbody>
  </table>
</template>

<script>
    export default {
      data () {
          return {
              primaryData: primaryData[0]
          };
      },
      mounted() {
      }
    };
</script>

<style scoped>

</style>