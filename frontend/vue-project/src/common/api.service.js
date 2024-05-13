import axios from 'axios';
import { API_URL } from "./config";

const instance = axios.create({
    baseURL: API_URL,
});


export async function getCategories(tableName) {
    const response = await instance.get(`/table/${tableName}`);
    return response.data;
}

export async function getUnienvUrl() {
    const response = await instance.get('/unienv/url');
    return response.data;
}