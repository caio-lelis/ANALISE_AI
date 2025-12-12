// src/pages/LoginUsuario.jsx
import { useState } from 'react';
import { api } from '@/api/client';
import { Button } from '@/components/ui/button';

export default function LoginUsuario() {
  const [username, setUsername] = useState('user@example.com');
  const [password, setPassword] = useState('password');
  const [error, setError] = useState('');

  const handleLogin = async () => {
    setError('');
    try {
      await api.usuarios.login({ username, password });
      window.location.href = '/dashboard';
    } catch (e) {
      setError('Falha no login do usuário.');
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center p-6">
      <div className="w-full max-w-sm bg-white border rounded-xl p-6 space-y-4">
        <h2 className="text-lg font-semibold">Login Usuário Geral</h2>
        {error && <p className="text-red-600 text-sm">{error}</p>}
        <input
          className="w-full border rounded p-2"
          placeholder="email/username"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
        />
        <input
          className="w-full border rounded p-2"
          placeholder="senha"
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />
        <Button onClick={handleLogin}>Entrar</Button>
        <p className="text-xs text-slate-500">
          Ainda não tem conta? O admin cria sua agência e adiciona menções.
        </p>
      </div>
    </div>
  );
}
