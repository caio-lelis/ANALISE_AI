// src/pages/Creditos.jsx
import { useState } from 'react';
import { Button } from '@/components/ui/button';

export default function Creditos() {
  const [quantidade, setQuantidade] = useState(100);
  const [mensagem, setMensagem] = useState('');

  const solicitar = () => {
    setMensagem(`Solicitação enviada para agência/admin: ${quantidade} menções.`);
    // Fluxo fora da API: o usuário contata a agência e realiza pagamento
    // Admin depois credita via painel (Agências)
  };

  return (
    <div className="space-y-4">
      <h1 className="text-xl font-semibold">Créditos</h1>
      <div className="bg-white border rounded-xl p-4 space-y-2">
        <input
          type="number"
          className="w-full border rounded p-2"
          value={quantidade}
          onChange={(e) => setQuantidade(Number(e.target.value))}
        />
        <Button onClick={solicitar}>Solicitar pacote</Button>
      </div>
      {mensagem && <p className="text-green-700 text-sm">{mensagem}</p>}
      <p className="text-xs text-slate-500">
        Após pagamento confirmado, o admin vai creditar suas menções. Acompanhe no Dashboard.
      </p>
    </div>
  );
}
