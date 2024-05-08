import axios from 'axios';
import { API_URL } from "./config";

const instance = axios.create({
    baseURL: API_URL,
});


export async function getCategories (tableName) {
    const response = await instance.get(`/table/${tableName}`);
    console.log(response);
    console.log(123);
    return response.data;
    // response.then((categoryArray) => {
    //     return categoryArray;
    // }).catch((error) => {
    //     console.log(error);
    // })
}

// const ApiService = {

//     get_categories (url, table) {
//         // console.log(url);
//         return Vue.axios.get(url, table).catch(error => {
//             throw new Error(`[RWV] ApiService ${error}`);
//         });
//     }
// }

// export default ApiService;