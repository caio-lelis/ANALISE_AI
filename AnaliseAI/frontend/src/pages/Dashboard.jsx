// src/pages/Dashboard.jsx
import { useEffect, useState } from 'react';
import { api } from '@/api/client';

export default function Dashboard() {
  const [me, setMe] = useState(null);
  const [error, setError] = useState('');

  // Como não há /me, exemplo: admin pode buscar um usuário específico; aqui vamos simular
  useEffect(() => {
    // Em um cenário real, teria endpoint para buscar dados do usuário logado.
    // Aqui, apenas exibimos instruções.
  }, []);

  return (
    <div className="space-y-4">
      <h1 className="text-xl font-semibold">Dashboard</h1>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="bg-white border rounded-xl p-4">
          <p className="text-sm text-slate-500">Menções disponíveis</p>
          <p className="text-2xl font-bold">—</p>
        </div>
        <div className="bg-white border rounded-xl p-4">
          <p className="text-sm text-slate-500">Menções totais</p>
          <p className="text-2xl font-bold">—</p>
        </div>
        <div className="bg-white border rounded-xl p-4">
          <p className="text-sm text-slate-500">Políticos monitorados</p>
          <p className="text-2xl font-bold">Carregue em Políticos</p>
        </div>
      </div>
      {error && <p className="text-red-600 text-sm">{error}</p>}
      <p className="text-sm text-slate-500">
        Vá em Créditos para solicitar pacotes; o admin adiciona via painel.
      </p>
    </div>
  );
}
