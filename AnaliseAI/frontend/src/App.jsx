// src/App.jsx
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import Layout from './Layout';
import Dashboard from './pages/Dashboard';
import Politicos from './pages/Politicos';
import Analises from './pages/Analises';
import Creditos from './pages/Creditos';
import Agencias from './pages/Agencias';
import LoginUsuario from './pages/LoginUsuario';
import LoginAdmin from './pages/LoginAdmin';
import Configuracoes from './pages/Configuracoes';
import { auth } from '@/api/auth';

function ProtectedRoute({ children, role }) {
  const ok =
    role === 'admin' ? auth.isAdminAuthenticated() : auth.isUserAuthenticated();
  if (!ok) return <Navigate to={role === 'admin' ? '/admin/login' : '/login'} replace />;
  return children;
}

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Public */}
        <Route path="/" element={<Navigate to="/login" replace />} />
        <Route path="/login" element={<LoginUsuario />} />
        <Route path="/admin/login" element={<LoginAdmin />} />

        {/* User */}
        <Route
          path="/dashboard"
          element={
            <ProtectedRoute role="user">
              <Layout currentPageName="Dashboard">
                <Dashboard />
              </Layout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/politicos"
          element={
            <ProtectedRoute role="user">
              <Layout currentPageName="Politicos">
                <Politicos />
              </Layout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/analises"
          element={
            <ProtectedRoute role="user">
              <Layout currentPageName="Analises">
                <Analises />
              </Layout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/creditos"
          element={
            <ProtectedRoute role="user">
              <Layout currentPageName="Creditos">
                <Creditos />
              </Layout>
            </ProtectedRoute>
          }
        />

        {/* Admin */}
        <Route
          path="/agencias"
          element={
            <ProtectedRoute role="admin">
              <Layout currentPageName="Agencias">
                <Agencias />
              </Layout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/config"
          element={
            <ProtectedRoute role="user">
              <Layout currentPageName="Configuracoes">
                <Configuracoes />
              </Layout>
            </ProtectedRoute>
          }
        />
      </Routes>
    </BrowserRouter>
  );
}
