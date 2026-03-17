import { useState } from 'react';

export default function SearchBar({ onSearch, onLLM }) {
  const [query, setQuery] = useState('');
  const [mode, setMode]   = useState('search'); // 'search' | 'ai'

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!query.trim()) return;
    mode === 'ai' ? onLLM(query) : onSearch(query);
  };

  return (
    <form onSubmit={handleSubmit} className='flex gap-2 w-full max-w-2xl mx-auto'>
      <div className='flex rounded-lg border border-gray-300 overflow-hidden flex-1'>
        <button type='button'
          className={`px-3 text-sm font-medium border-r ${mode==='search' ? 'bg-indigo-600 text-white' : 'bg-white text-gray-600'}`}
          onClick={() => setMode('search')}>Search</button>
        <button type='button'
          className={`px-3 text-sm font-medium ${mode==='ai' ? 'bg-indigo-600 text-white' : 'bg-white text-gray-600'}`}
          onClick={() => setMode('ai')}>✨ AI</button>
        <input
          className='flex-1 px-4 py-2 outline-none text-gray-800'
          placeholder={mode==='ai' ? 'Describe what you want to read...' : 'Search by title, author, genre...'}
          value={query}
          onChange={e => setQuery(e.target.value)}
        />
      </div>
      <button type='submit'
        className='bg-indigo-600 hover:bg-indigo-700 text-white px-6 py-2 rounded-lg font-medium transition-colors'>
        Go
      </button>
    </form>
  );
}
