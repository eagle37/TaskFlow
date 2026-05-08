import api from "./axiosInstance";

export const getAllUsers = () => api.get("/admin/users");
export const getAllTasksAdmin = () => api.get("/admin/tasks");
export const deleteTaskAdmin = (id) => api.delete(`/admin/tasks/${id}`);
