// src/pages/Politicos.jsx
import { useEffect, useState } from 'react';
import { api } from '@/api/client';
import { Button } from '@/components/ui/button';

export default function Politicos() {
  const [list, setList] = useState([]);
  const [form, setForm] = useState({ nome: '', cargo: '', usr_face: '', usr_insta: '', usr_twitter: '', usr_tiktok: '' });
  const [editing, setEditing] = useState(null);
  const [error, setError] = useState('');

  const load = async () => {
    try {
      const data = await api.politicos.all();
      setList(data || []);
    } catch (e) {
      setError('Erro ao carregar políticos.');
    }
  };

  useEffect(() => { load(); }, []);

  const handleCreate = async () => {
    setError('');
    try {
      await api.politicos.create(form);
      setForm({ nome: '', cargo: '', usr_face: '', usr_insta: '', usr_twitter: '', usr_tiktok: '' });
      load();
    } catch (e) {
      setError('Erro ao criar político.');
    }
  };

  const handleUpdate = async () => {
    if (!editing) return;
    setError('');
    try {
      await api.politicos.update(editing.id, form);
      setEditing(null);
      setForm({ nome: '', cargo: '', usr_face: '', usr_insta: '', usr_twitter: '', usr_tiktok: '' });
      load();
    } catch (e) {
      setError('Erro ao atualizar político.');
    }
  };

  const handleDelete = async (id) => {
    setError('');
    try {
      await api.politicos.delete(id);
      load();
    } catch (e) {
      setError('Erro ao deletar político.');
    }
  };

  const startEdit = (p) => {
    setEditing(p);
    setForm({
      nome: p.nome,
      cargo: p.cargo,
      usr_face: p.usr_face,
      usr_insta: p.usr_insta,
      usr_twitter: p.usr_twitter,
      usr_tiktok: p.usr_tiktok,
    });
  };

  return (
    <div className="space-y-6">
      <h1 className="text-xl font-semibold">Políticos</h1>
      {error && <p className="text-red-600 text-sm">{error}</p>}
      <div className="bg-white border rounded-xl p-4 space-y-3">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
          {['nome','cargo','usr_face','usr_insta','usr_twitter','usr_tiktok'].map((k) => (
            <input
              key={k}
              className="w-full border rounded p-2"
              placeholder={k}
              value={form[k]}
              onChange={(e) => setForm((f) => ({ ...f, [k]: e.target.value }))}
            />
          ))}
        </div>
        <div className="flex gap-2">
          {!editing ? (
            <Button onClick={handleCreate}>Criar político</Button>
          ) : (
            <>
              <Button onClick={handleUpdate}>Salvar</Button>
              <Button variant="outline" onClick={() => { setEditing(null); setForm({ nome:'', cargo:'', usr_face:'', usr_insta:'', usr_twitter:'', usr_tiktok:'' }); }}>
                Cancelar
              </Button>
            </>
          )}
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {list.map((p) => (
          <div key={p.id} className="bg-white border rounded-xl p-4 space-y-1">
            <p className="font-semibold">{p.nome}</p>
            <p className="text-sm text-slate-600">{p.cargo}</p>
            <div className="text-xs text-slate-500">
              <p>FB: {p.usr_face}</p>
              <p>IG: {p.usr_insta}</p>
              <p>TW: {p.usr_twitter}</p>
              <p>TT: {p.usr_tiktok}</p>
            </div>
            <div className="flex gap-2 pt-2">
              <Button variant="outline" onClick={() => startEdit(p)}>Editar</Button>
              <Button variant="outline" onClick={() => handleDelete(p.id)}>Excluir</Button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
