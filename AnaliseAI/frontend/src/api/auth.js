// src/api/auth.js
export const auth = {
  isUserAuthenticated: () => !!localStorage.getItem('user_token'),
  isAdminAuthenticated: () => !!localStorage.getItem('admin_token'),
  logoutUser: () => localStorage.removeItem('user_token'),
  logoutAdmin: () => localStorage.removeItem('admin_token'),
};
