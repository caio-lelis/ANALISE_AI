// src/utils.js
export function createPageUrl(page) {
  const map = {
    Dashboard: '/dashboard',
    Politicos: '/politicos',
    Analises: '/analises',
    Creditos: '/creditos',
    Agencias: '/agencias',
    Configuracoes: '/config',
  };
  return map[page] || '/dashboard';
}
