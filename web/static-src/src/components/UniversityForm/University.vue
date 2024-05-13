<template>
  <form method="post" action=""><br>
    <div class="card-title text-center"><h2>Форма на заполнение университетской помощи</h2></div>
    <br><input type="hidden" name="csrfmiddlewaretoken"
               value="KL24rq3dFe5GxtTK77X3YkUlBjM5ZlRBNVSet8NFdiZBTN3WcvjOm77LrG1l3GwB">
    <div class="card-body">
      <div class="row">
        <div class="col"><label for="id_surname">Фамилия</label><input type="text" name="surname"
                                                                       class="form-control form-label" maxlength="100"
                                                                       required="" id="id_surname"></div>
        <div class="col"><label for="id_name">Имя</label><input type="text" name="name" class="form-control form-label"
                                                                maxlength="100" required="" id="id_name"></div>
      </div>
      <div class="row">
        <div class="col"><label for="id_middle_name">Отчество</label><input type="text" name="middle_name"
                                                                            class="form-control form-label"
                                                                            placeholder="необязательное поле"
                                                                            maxlength="100" id="id_middle_name"></div>
        <div class="col"><label for="id_birth_date">Дата рождения</label><input type="date" name="birth_date"
                                                                                class="form-control" required=""
                                                                                id="id_birth_date"></div>
      </div>
      <div class="row">
        <div class="col"><label for="id_cours">Курс</label><input type="number" name="cours"
                                                                  class="form-control form-label" required=""
                                                                  id="id_cours"></div>
        <div class="col"><label for="id_group_number">Группа</label><input type="text" name="group_number"
                                                                           class="form-control form-label"
                                                                           maxlength="10" required=""
                                                                           id="id_group_number"></div>
      </div>
      <div><label for="">Адрес регистрации</label></div>
      <div class="row">
        <div class="col"><label for="id_passport_serial">Серия паспорта</label><input type="number"
                                                                                      name="passport_serial"
                                                                                      class="form-control form-label"
                                                                                      required=""
                                                                                      id="id_passport_serial"></div>
        <div class="col"><label for="id_passport_number">Номер паспорта</label><input type="number"
                                                                                      name="passport_number"
                                                                                      class="form-control form-label"
                                                                                      required=""
                                                                                      id="id_passport_number"></div>
        <div class="col"><label for="id_issue_date">Дата выдачи</label><input type="date" name="issue_date"
                                                                              class="form-control" required=""
                                                                              id="id_issue_date"></div>
      </div>
      <div class="row">
        <div><label for="id_issue_by_whom">Кем выдан</label><input type="text" name="issue_by_whom"
                                                                   class="form-control form-label" required=""
                                                                   id="id_issue_by_whom"></div>
      </div>
      <div class="row">
        <div class="col"><label for="id_inn">ИНН</label><input type="number" name="inn" class="form-control form-label"
                                                               required="" id="id_inn"></div>
        <div class="col"><label for="id_snils">СНИЛС</label><input type="number" name="snils"
                                                                   class="form-control form-label" min="0"
                                                                   max="9223372036854775807" required="" id="id_snils">
        </div>
      </div>
      <div class="row">
        <div class="col"><label for="id_contact_number">Контактный номер</label><input type="number"
                                                                                       name="contact_number"
                                                                                       class="form-control form-label"
                                                                                       required=""
                                                                                       id="id_contact_number"></div>
        <div class="col"><label for="">Полное гос. обеспечение</label>
          <div style="margin-left: 15%; margin-top: 3%;">
            <div class="form-check-inline btn-xs" style="margin-right: 15%;"><label for="id_state_provision_0"><input
                type="radio" name="state_provision" class="form-label" maxlength="3" id="id_state_provision_0"
                required="" value="да"> Да</label></div>
            <div class="form-check-inline btn-xs" style="margin-right: 15%;"><label for="id_state_provision_1"><input
                type="radio" name="state_provision" class="form-label" maxlength="3" id="id_state_provision_1"
                required="" value="нет"> Нет</label></div>
          </div>
        </div>
      </div>
      <div class="row">
        <div class="col"><label for="id_disability">Инвалидность</label><select name="disability"
                                                                                class="form-check form-label form-select disability haveDisability"
                                                                                id="id_disability">
          <option value="0">Нет</option>
          <option value="1">1 группы</option>
          <option value="2">2 группы</option>
        </select></div>
        <div class="col"><!--v-if--></div>
      </div>
      <input type="submit" class="btn btn-primary" value="Сгенерировать" style="margin: 10px auto; display: flex;">
    </div>
  </form>
</template>