import Vue from 'vue';
import axios from 'axios';
import VueAxios from "vue-axios";
import { API_URL } from "@/common/config";

const instance = axios.create({
    baseURL: API_URL
});

const ApiService = {

    get_categories (url, table) {
        // console.log(url);
        return Vue.axios.get(url, table).catch(error => {
            throw new Error(`[RWV] ApiService ${error}`);
        });
    }
}

export default ApiService;