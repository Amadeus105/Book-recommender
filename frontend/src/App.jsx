import { useState, useEffect } from 'react';
import { searchBooks, listBooks, getRecommend, llmRecommend } from './api';
import BookCard from './components/BookCard';
import SearchBar from './components/SearchBar';

export default function App() {
  const [books, setBooks]         = useState([]);
  const [selected, setSelected]   = useState(null);
  const [recs, setRecs]           = useState([]);
  const [loading, setLoading]     = useState(false);
  const [recLabel, setRecLabel]   = useState('');

  useEffect(() => {
    listBooks(0, 20).then(r => setBooks(r.data));
  }, []);

  const handleSearch = async (q) => {
    setLoading(true);
    const r = await searchBooks(q);
    setBooks(r.data); setSelected(null); setRecs([]);
    setLoading(false);
  };

  const handleLLM = async (q) => {
    setLoading(true);
    setRecLabel(`AI picks for: "${q}"`);
    const r = await llmRecommend(q, 6);
    setRecs(r.data); setBooks([]); setSelected(null);
    setLoading(false);
  };

  const handleSelect = async (book) => {
    setSelected(book);
    setLoading(true);
    const r = await getRecommend(book.id, 6);
    setRecs(r.data); setRecLabel(`Because you liked "${book.title}"`);
    setLoading(false);
  };

  return (
    <div className='min-h-screen bg-gray-50'>
      <header className='bg-white border-b shadow-sm py-6 px-4'>
        <h1 className='text-3xl font-bold text-center text-indigo-700 mb-4'>📚 Book Recommender</h1>
        <SearchBar onSearch={handleSearch} onLLM={handleLLM} />
      </header>
      <main className='max-w-5xl mx-auto p-6 space-y-10'>
        {loading && <p className='text-center text-gray-500 animate-pulse'>Loading...</p>}

        {recs.length > 0 && (
          <section>
            <h2 className='text-xl font-semibold text-gray-700 mb-4'>{recLabel}</h2>
            <div className='grid gap-4 sm:grid-cols-2 lg:grid-cols-3'>
              {recs.map(b => <BookCard key={b.id} book={b} onClick={handleSelect} />)}
            </div>
          </section>
        )}

        {books.length > 0 && (
          <section>
            <h2 className='text-xl font-semibold text-gray-700 mb-4'>Books</h2>
            <div className='grid gap-4 sm:grid-cols-2 lg:grid-cols-3'>
              {books.map(b => <BookCard key={b.id} book={b} onClick={handleSelect} />)}
            </div>
          </section>
        )}
      </main>
    </div>
  );
}
