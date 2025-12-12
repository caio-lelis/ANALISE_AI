// src/pages/Analises.jsx
import { useState } from 'react';
import { Button } from '@/components/ui/button';

export default function Analises() {
  const [politicoId, setPoliticoId] = useState('');
  const [resultado, setResultado] = useState('');
  const [error, setError] = useState('');

  const executarAnalise = async () => {
    setError('');
    setResultado('');
    try {
      // Exemplo: chamada a um endpoint interno seu que faz scraping e debita 1 menção
      // Substitua por sua rota real (ex: /api/analises/run?politico_id=...)
      const res = await fetch(`/api/analises/run?politico_id=${politicoId}`, {
        headers: { Authorization: `Bearer ${localStorage.getItem('user_token')}` },
      });
      if (!res.ok) throw new Error('Falha na análise');
      const data = await res.json().catch(() => ({}));
      setResultado(JSON.stringify(data, null, 2));
    } catch (e) {
      setError('Erro ao executar análise (verifique créditos).');
    }
  };

  return (
    <div className="space-y-4">
      <h1 className="text-xl font-semibold">Análises</h1>
      {error && <p className="text-red-600 text-sm">{error}</p>}
      <div className="bg-white border rounded-xl p-4 space-y-2">
        <input
          className="w-full border rounded p-2"
          placeholder="ID do político"
          value={politicoId}
          onChange={(e) => setPoliticoId(e.target.value)}
        />
        <Button onClick={executarAnalise}>Executar análise (consome 1 menção)</Button>
      </div>
      {resultado && (
        <div className="bg-white border rounded-xl p-4">
          <pre className="text-xs whitespace-pre-wrap">{resultado}</pre>
        </div>
      )}
    </div>
  );
}
