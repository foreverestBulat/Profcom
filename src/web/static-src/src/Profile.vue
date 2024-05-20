<script setup>

</script>

<template>
  <table class="table table-hover table-bordered mt-5">
      <tbody class="table-group-divider" style="border-top-color:#0069d9">
          <tr>
            <th scope="row">ФИО</th>
              <td>
                {{primaryData.surname}} {{ primaryData.name.split(' ')[0] }} {{primaryData.middle_name}}
              </td>
          </tr>
          <tr>
              <th scope="row">Институт</th>
              <td>
                  ИТИС
              </td>
          </tr>
          <tr>
              <th scope="row">Курс</th>
              <td>
                  {{ primaryData.cours }}
              </td>
          </tr>
          <tr>
              <th scope="row">Группа</th>
              <td>
                  {{ primaryData.group_number }}
              </td>
          </tr>
      </tbody>
  </table>
</template>

<script>
    export default {
      data () {
          return {
              primaryData: primaryData
          };
      },
      mounted() {
      }
    };
</script>

<style scoped>

</style>