// src/pages/Agencias.jsx
import { useEffect, useState } from 'react';
import { api } from '@/api/client';
import { Button } from '@/components/ui/button';

export default function Agencias() {
  const [list, setList] = useState([]);
  const [error, setError] = useState('');
  const [credito, setCredito] = useState({});

  const load = async () => {
    setError('');
    try {
      const data = await api.usuarios.all();
      setList(data || []);
    } catch {
      setError('Erro ao carregar agências (usuários gerais).');
    }
  };

  useEffect(() => { load(); }, []);

  const creditar = async (userId) => {
    setError('');
    const qtd = Number(credito[userId] || 0);
    if (!qtd || qtd <= 0) return;
    try {
      await api.usuarios.patchMencoes(userId, qtd);
      setCredito((c) => ({ ...c, [userId]: '' }));
      load();
    } catch {
      setError('Erro ao creditar menções.');
    }
  };

  return (
    <div className="space-y-4">
      <h1 className="text-xl font-semibold">Agências</h1>
      {error && <p className="text-red-600 text-sm">{error}</p>}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {list.map((u) => (
          <div key={u.id} className="bg-white border rounded-xl p-4 space-y-1">
            <p className="font-semibold">{u.nome}</p>
            <p className="text-sm text-slate-600">{u.email}</p>
            <p className="text-xs text-slate-500">CPF: {u.cpf}</p>
            <div className="flex gap-4 pt-2">
              <div>
                <p className="text-xs text-slate-500">Menções disp.</p>
                <p className="text-lg font-bold">{u.qntd_mencoes_disp}</p>
              </div>
              <div>
                <p className="text-xs text-slate-500">Menções total</p>
                <p className="text-lg font-bold">{u.qntd_mencoes_total}</p>
              </div>
            </div>
            <div className="flex gap-2 pt-2">
              <input
                className="border rounded p-2 w-32"
                type="number"
                placeholder="Qtd"
                value={credito[u.id] || ''}
                onChange={(e) => setCredito((c) => ({ ...c, [u.id]: e.target.value }))}
              />
              <Button onClick={() => creditar(u.id)}>Creditar</Button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
